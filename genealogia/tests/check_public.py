"""Public checks only. No family password or private browser session required."""
import argparse
import base64
import gzip
import hashlib
import json
from pathlib import Path
import re
import secrets
import subprocess
from urllib.request import urlopen


ROOT = Path(__file__).resolve().parents[1]
SITE = "https://fedeloz.github.io/genealogia/"
VIEWS = ("", "atlas", "sources", "stories", "circle", "routes", "archive", "stats")
MAP = "cartografia-historica.json"
ALIASES = ("index.html", "?v=31", "?v=35", "?v=31&view=atlas", "?view=stories&v=31")


def check(ok, label):
    if not ok:
        raise SystemExit("FAIL: " + label)


def check_local(html, atlas):
    check(f'<link rel="canonical" href="{SITE}">' in html, "canonical URL")
    check(sorted(p.name for p in ROOT.glob("*.html")) == ["index.html"], "extra HTML entry point")
    script, = re.findall(r"<script>(.*?)</script>", html, re.S)
    match = re.search(r"const payload=(\{[^}]+\});", script)
    check(match, "encrypted envelope missing")
    payload = json.loads(match[1])
    check(set(payload) == {"salt", "nonce", "cipher"}, "unexpected envelope fields")
    sizes = {k: len(base64.b64decode(v, validate=True)) for k, v in payload.items()}
    check(sizes["salt"] == 16 and sizes["nonce"] == 12 and sizes["cipher"] > 16,
          "invalid envelope sizes")
    for marker in ("PBKDF2", "iterations:600000", "SHA-256", "AES-GCM", "length:256",
                   "DecompressionStream('gzip')", "frame.setAttribute('sandbox'"):
        check(marker in script, "wrapper changed, review " + marker)
    check(not re.search(r"\b(?:const|let|var)\s+(?:data|storyData)\s*=", html),
          "unexpected plaintext data declaration")
    result = subprocess.run(["node", "--check"], input=script, text=True, capture_output=True)
    check(result.returncode == 0, "wrapper JS syntax")
    geo = json.loads(atlas)
    check(geo.get("license_text") and geo.get("source_url"), "map attribution")
    snapshots = geo["snapshots"]
    check(len(snapshots) >= 21, "missing historical maps")
    for year, polygons in snapshots.items():
        check(year.isdigit() and polygons, "empty or invalid snapshot")
        for name, group, ring in polygons:
            check(len(ring) >= 3 and all(-180 <= x <= 180 and -90 <= y <= 90 for x, y in ring),
                  "invalid map coordinates")
    print("OK: envelope structure, JS syntax and", len(snapshots), "historical maps")
    return html.replace(match[1], "FIXTURE_PAYLOAD", 1)


def check_site(page, atlas):
    for suffix in ["?view=" + v if v else "" for v in VIEWS] + list(ALIASES) + [MAP]:
        expected = atlas if suffix == MAP else page
        with urlopen(SITE + suffix, timeout=35) as response:
            check(response.status == 200 and response.read(len(expected) + 1) == expected,
                  "deployment mismatch " + (suffix or "/"))
    print("OK: all routes, old links and map bytes match local files")


def check_browser(template, chromium):
    from cryptography.hazmat.primitives.ciphers.aead import AESGCM
    from playwright.sync_api import sync_playwright

    # Only a synthetic archive reaches the browser. The marker mirrors the deep-link hook.
    sample = b"""<!doctype html><body>tree<script>
    function showTab(v){document.body.textContent=v===true?"atlas":v}
    if(location.hash==='#atlas')showTab(true);</script></body>"""
    password = secrets.token_hex(18)
    salt, nonce = secrets.token_bytes(16), secrets.token_bytes(12)
    key = hashlib.pbkdf2_hmac("sha256", password.encode(), salt, 600000, 32)
    cipher = AESGCM(key).encrypt(nonce, gzip.compress(sample), None)
    envelope = dict(salt=salt, nonce=nonce, cipher=cipher)
    mock = template.replace("FIXTURE_PAYLOAD", json.dumps({
        k: base64.b64encode(v).decode("ascii") for k, v in envelope.items()
    }))
    origin = "https://localhost/"

    def offline(route):
        if route.request.resource_type == "document" and route.request.url.startswith(origin):
            route.fulfill(content_type="text/html; charset=utf-8", body=mock)
        else:
            route.abort()

    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=chromium)
        for width, height in [(320, 568), (390, 844), (1366, 768)]:
            page = browser.new_page(viewport={"width": width, "height": height})
            page.set_default_timeout(7000)
            errors = []
            page.on("pageerror", lambda _: errors.append(True))
            page.route("**/*", offline)
            for view in VIEWS:
                page.goto(origin + ("?view=" + view if view else ""))
                check(page.evaluate("document.documentElement.scrollWidth <= innerWidth"),
                      "horizontal overflow")
                if not view:
                    page.fill("#password", "invalid")
                    page.click("#submit")
                    page.wait_for_selector("#msg:not(:empty)")
                    page.wait_for_selector("#submit:enabled")
                    check(not page.locator("iframe").count(), "invalid access")
                page.fill("#password", password)
                page.press("#password", "Enter")
                frame = page.frame_locator("iframe")
                frame.locator("body").filter(has_text=view or "tree").wait_for()
                check(not page.locator("#password").count() and not errors, "browser error")
            for suffix in ALIASES:
                page.goto(origin + suffix)
                view = "stories" if "view=stories" in suffix else "atlas" if "view=atlas" in suffix else ""
                check(page.url == origin + ("?view=" + view if view else ""), "legacy link")
                page.fill("#password", password)
                page.press("#password", "Enter")
                frame = page.frame_locator("iframe")
                frame.locator("body").filter(has_text=view or "tree").wait_for()
            # Simulate the restricted navigation messages from an opaque iframe.
            child = page.frames[1]
            child.evaluate("""() => {
              addEventListener("message", e => {
                if(e.data.type==="archive-pop")document.body.textContent=e.data.view
              })
              parent.postMessage({type:"archive-view", view:"archive"}, "*")
            }""")
            page.wait_for_url(origin + "?view=archive")
            page.go_back()
            child.locator("body").filter(has_text="stories").wait_for()
            page.go_forward()
            child.locator("body").filter(has_text="archive").wait_for()
            check(not errors, "navigation error")
            page.close()
            print("OK: synthetic login and routes at width", width)
        browser.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--live", action="store_true", help="compare Pages bytes")
    parser.add_argument("--browser", action="store_true", help="test offline synthetic data")
    parser.add_argument("--chromium", help="optional Chromium executable path")
    args = parser.parse_args()
    page_bytes = (ROOT / "index.html").read_bytes()
    atlas_bytes = (ROOT / MAP).read_bytes()
    template = check_local(page_bytes.decode("utf-8"), atlas_bytes)
    if args.browser:
        check_browser(template, args.chromium)
    if args.live:
        check_site(page_bytes, atlas_bytes)
