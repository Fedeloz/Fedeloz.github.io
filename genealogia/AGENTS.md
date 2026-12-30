# Genealogía — agent handoff

This subdirectory is the private family archive served at /genealogia/. Read this file before touching it. It is intentionally safe for a PUBLIC repository. The detailed research checkpoint is a separate private AGENTS.md supplied to the owner; request it from the owner or their authorized workspace before acting on specific identities. The encrypted archive itself is the canonical structured data and evidence.

## Goals
- Trace both family lines as far back as documentary evidence permits, focusing on weak paternal branches and earliest generations.
- Improve occupations, births, marriages, deaths, places, migration and historical narratives. Preserve source links and original folio/record numbers.
- Clearly differentiate documented facts, transcriptions, estimated dates, family testimony, probable links, hypotheses and unresolved homonyms. No speculative ancestry as fact.
- Spanish interface; ancestors above descendants, years on vertical axis, spouses adjacent, siblings share a parental junction. Keep zoom/pan, people cards, photos, map/atlas, sources ranking, stories and filters.
- Do not infer proof of nobility or royal descent from a surname or coat of arms. Historical claims must be tied to the actual subject.

## Security / deployment
- Public GitHub Pages repository: **never** commit plaintext genealogy, living-person data, portrait files that expose private relationships, passwords, credentials, decrypted HTML, GEDCOMs, or sensitive archival requests. No secrets in commit messages, logs, screenshots or URLs. A password-only UI hiding an unencrypted JS payload is NOT sufficient.
- `genealogia/index.html` is the canonical encrypted wrapper. It uses a fresh random salt and nonce, PBKDF2-HMAC-SHA256 (600,000 iterations), AES-256-GCM and compressed gzip UTF-8 HTML. Preserve those settings and inspect the implementation for the exact envelope before editing. The owner can supply access securely. Never reset or weaken the password without authorization.
- Decrypt only in a private authorized workspace. Do not pass unlocked data into public tools. Reencrypt before upload. Delete temporary plaintext when appropriate.
- Fetch the latest branch and blob SHA before editing; avoid overwriting concurrent research. The encrypted archive blob in the 2026-12-26 archive update is `567e448d502a39431a81e3d350e8854ca3796f47` (historical snapshot only).
- Preserve all existing fields and source records. Inside the decrypted HTML, find the JSON constants `data` and `storyData`; inspect actual schema before changing. Existing fields include `profession`, `professionStatus`, `auditStatus`, and parent-confidence markers.
- Validate JSON, unique IDs, parent and spouse referential integrity, reciprocal relationship fields, no ancestor cycles, unmatched dates, potential duplicate names, and layout bounds. Never auto-merge same names.
- Check JavaScript syntax with Node, layout overlap and spouse adjacency; actually test the unlocked site with the owner's authorized access when possible. Verify encrypted payload round-trip and served build bytes after deploy; do not claim browser UI testing based solely on syntax/layout simulation.
- Current compact geometry: W=200, H=134, DX=214, DY=6.0, M=65, TOP=54 (verify current source), with a chronological Y axis. Preserve deep links `?view=atlas`, `?view=sources`, `?view=stories`.

## Tree and image checks
- Preserve both views of the chronological tree. The overview groups unique people by generation and side, maternal on the left and paternal on the right. The detail view keeps the chronological axis. Check that overview counts reconcile with all positioned ancestors, and review any new shared ancestor before merging branches.
- On narrow screens verify all eight tabs, branch buttons, zoom transition, generation lists, people search and family navigation. Test all cards for overlap and correct side. Check couples, sibling junctions, reciprocal navigation and links from other tabs. Center a single child under the parents’ junction when space permits. Check distinct generations outside the two ascents separately. Keep provisional dates out of verified event fields, counts and map locations.
- Keep source, attribution, portrait crop and evidence level inside the encrypted archive. Distinguish publication date from capture date, direct ancestry from collateral links, and unidentified group photos from attributed portraits. Inspect the actual image and caption before assigning a face. Check image enlargement and filters offline.
- Watch the encrypted file size. If it exceeds a connector's inline file limit, use a verified full blob read. Never truncate the document or publish unencrypted sidecars.

## Coordination and repeatable checks
- One scheduled writer handles research and incoming archive replies. Scheduled monitoring and reporting are read-only. Check the latest private log before a manual pass. Reconcile any overlapping work and never force-push.
- Read the current main commit, tree and relevant blobs. Base the new tree on that exact tree, review the changed paths and update only if the expected branch head still matches. On a conflict, read the new state and reapply still-relevant changes. Use optimistic version checks for the private log too.
- From the repository root, run `python3 genealogia/tests/check_public.py` with Python 3 and Node. Add `--browser` with Playwright, Chromium and cryptography installed. Supply `--chromium /path/to/chromium` for a system binary. This uses synthetic content offline and never needs the owner's password. Use `--live` after Pages deploys to compare all eight URLs and the historical basemap with the current checkout.
- For changes confined to the public screen, verify that the encrypted envelope and unlocking script remain byte-identical. Separately test the actual private tree when authorized access is available. The public checks cannot verify family relationships, identify every disclosure or prove a successful real unlock.
- If private access is unavailable, preserve the payload and queue evidence privately with source, location within the record, interpretation, competing identities and the missing test. In the private log distinguish research completed from changes deployed. Keep personal contact details, message IDs and automation configuration out of this repository.
- Keep the basemap attribution and license. A historical border snapshot is geographic context only. Avoid treating it as evidence of migration or nationality.

## Canonical links and future imports
- Publish one index at [the canonical directory](https://fedeloz.github.io/genealogia/). Do not create versioned HTML copies or require a version query. Compare the deployed bytes for the directory, index.html, legacy version queries, all supported views and mixed legacy links. Preserve view-only back and forward navigation. Allow only known view names in messages from the sandboxed frame, and test that cached entry never causes a reload loop. Hosting cache lifetimes are controlled by Pages.
- Inside the encrypted HTML, preserve the source inventory in `accessions`. Keep source rows separate from graph IDs and record the reason for every tentative or unresolved match. Check source hashes, group portrait variants, and verify links to all profiles sharing a single document. For page images, compare the PDF and printed numbering and retain the citation to the complete issue. Resolve story references by document hash when issue page numbers repeat.
- Count added profiles separately from existing records, unlinked rows, image variants, new profile pictures, documentary citations and unique records. Check the generation depth and both directions of navigation after linking a new branch.

## Evidence and counting checks
- After importing data from an index, count distinct linked profiles separately from archival entries. Reconcile summary counters with their labels. Cite the register, folio, entry number and field used. Do not equate event and ceremony dates.
- Preserve earlier evidence when refining a date. Review evidenceCaution, birthCandidates and date confidence fields in cards, search and atlas. When resolving a conflict, update the structured flags with the supporting evidence so that stale warnings do not survive.
- Keep a residence separate from a birthplace. Show the residence only from its source year. Do not infer a building's coordinates from a modern namesake.
- Keep oral testimony in the encrypted record with the speaker, date received, competing readings and scope of each claim. Count it separately from archival documents. Check the speaker and co-parent references, and avoid inferring a marriage, another surname or a vital date from a parent link.
- In `researchFiles`, link each open question to the relevant IDs. Verify the archive filters, linked dossiers and catalogue coverage. Use `placeUnderReview` for conflicting locations and check exclusion from the atlas when estimates are off. A catalogue entry documents availability, never a personal event.

## Additional views and media

- Keep the eight entry points working after unlock. Test the default tree and the allowlisted view values `circle`, `routes`, `archive`, `atlas`, `sources`, `stories`, and `stats`. Route names alone are public. Do not put profile identifiers, search text or personal routes in browser URLs.
- Retrieve the full encrypted file via Git or the blob API when an inline read is limited. For large writes assemble complete bytes in memory and verify the resulting Git blob SHA against `git hash-object` before using it. Keep the payload self-contained, including images and documentary excerpts. Remove temporary decrypted working material after verification.
- In the encrypted page, preserve `inventory`, `sheetTitles`, `savedImages`, `trips` and `worldOutline` along with the canonical data and stories. Use stable IDs. Append source references to the existing document lists. Verify any numbered cross-references if changing the order of documents or stories.
- Validate a sample of images against the page in the cited PDF, including the distinction between printed and PDF page numbers. Verify stored media with no external requests. Distinguish a citation in a research file from a direct personal event and a literal index extract from an image of an original record.
- Check the wheel and fan from several central profiles. Sosa numbers are relative to the selected center. Keep maternal ancestry on the left. Do not assign an unspecified parental role by elimination. Count unique people separately from repeated sectors.
- Default to the full recorded depth. Traverse recorded parent links without allocating empty slots exponentially. Test deep, shallow and parentless centers, manual depth limits, the home action and zoom on narrow screens.
- Map only evidence-backed locations, marking uncertain links, non-chronological place pairs, and location precision. Check sources and year labels for every new route. Maintain attribution for [Natural Earth](https://www.naturalearthdata.com/) land outlines. Never use a remote geocoder with private data.
- Check the world and domestic lists against the route inventory. Keep open questions in `routeDossiers`, validate its story references and test both directions of navigation. Leave undated places and exhibition venues out of animated journeys.

## Statistics checks
- After unlock, test both date modes, each branch, generation selection, profile links and ties at mobile and desktop widths. Reconcile the plot, detail, table and sample totals. Test a birthday boundary, leap day, missing year, single observation and a person reachable by two ancestral paths.
- Compute completed ages from the recorded dates. Keep bounded, projected and uncertain dates out. Show partial-year intervals and label aggregates based on midpoints. A descriptive variance uses divisor n and is hidden below two observations. Describe age at death, without claiming a population life expectancy.
- Use the shortest parent path from the tree center for generation numbers. Count mutual partners once, shared children from explicit parent links, and distinct descendants across all paths. Exclude expected births until a birth is recorded. Keep the underlying records and all computed values inside the encrypted page.

## Research method
1. Search parish baptism, marriage and death indexes first. Match parents, spouses, approximate age, locations and siblings, not just surnames.
2. Use municipal censuses, Catastro de Ensenada, notarial documents, court records, diocesan archives and contemporary newspapers as independent evidence. A marriage/death location is not automatically a birthplace.
3. Geneanet is an excellent lead but may contain copied errors. Separate independently supported records from multiple trees that copy the same source. Note precise source citation, URL, folio, date, and what it proves.
4. For historical migration, use passenger licences, testaments, arrival lists and residence evidence separately. A voyage plan or a name match is not proof of departure or ancestry. If a family has a connection to an enslaver, describe the historical record accurately without unsupported interpretations.
5. For hidalguía, distinguish a petition, judgment, official admission and later family tradition. The Solar de Tejada has historical evidence from 1460 but legendary medieval origins are not documented genealogical links. Verify a person's family branch, not merely a collective privilege.
6. Never invent dates. If display positioning needs an estimate, mark it clearly and retain the actual date field as unknown. Do not manufacture birthplace from surname.
7. Keep a log of unsuccessful searches, contradictions, exact unresolved identity pairs, and next best source. Do not keep rescraping the same documents. Respect site limits and public access controls; pursue alternative authorized sources or archive replies when needed.
8. Update the private project checkpoint after significant findings. Contact archives only with the owner's approval for the specific communication; avoid duplicate requests and unnecessary personal data.

## Key public research entry points
- [PARES](https://pares.cultura.gob.es/): national archives and court files. On 25 Dec 2026 the search endpoint returned HTTP 429; respect rate limits, retry later.
- [Íllora historical archive](https://historia.illora.com/): local historical publications, parish indexes, 16th-century notarial transcriptions, migration records.
- [La Rioja Catastro de Ensenada](https://catastrodeensenada.larioja.org/archivo.html): municipal censal books, searchable by locality and document type. [Inventory](https://catastrodeensenada.larioja.org/pdf/cme-inventario02.pdf).
- [Diocesan archive of La Rioja](https://patrimonio.iglesiaenlarioja.org/): parish book coverage.
- [Municipal archive of Málaga](https://archivomunicipal.malaga.eu/): censuses and historical records.
- [Historical press](https://prensahistorica.mcu.es/) and [BOE historical gazette](https://www.boe.es/buscar/gazeta.php).
- [Solar de Tejada historical documents](https://www.solardetejada.es/privilegios-1460.html); [official BIC declaration](https://boe.es/diario_boe/txt.php?id=BOE-A-2016-6910).
- [Academic genealogical project Sanchiz/Gayol/Soto](https://gw.geneanet.org/sanchiz); consult source citations and find originals.

## Before concluding
State exactly what is newly confirmed vs probable, what changed in the archive, and which remaining link has the best prospect. Do not claim a new generation without demonstrating the connecting relationship. Do not disclose private family data in public issue or PR bodies.

## Individual family portal and encrypted requests
- The public encrypted wrapper supports individual account login and the original owner recovery password. Do not remove the account UI, opaque frame sandbox or CSP; preserve the `archiveCenterById` hook inside the encrypted archive. The chronological tree focuses the account's existing person node; the circular view calculates ancestry from that person's center. Statistics retain their existing family-wide scope.
- The private portal backend holds encrypted request content, replies, attachments and video; its authenticated account wrappers are version-specific. **Before publishing every newly re-encrypted HTML payload**, the authorized single writer must synchronize account wraps for that exact payload with the private provisioning tool, and check its success before push. Never expose the master password, individual credentials, backend administrator token, private state, request plaintext, or documentary source or ciphertext download URLs in this repository. Private deployment and maintenance instructions are in the owner-controlled workspace; if unavailable, stop before publishing the new payload and reconcile access.
- Verify individual login, actual profile center, legacy recovery, deep links, mobile/desktop layout, and access isolation after every relevant change. The private requests queue is not an authoritative genealogical source; each incoming correction must be assessed against evidence and the existing confidence labels before entering the archive.
