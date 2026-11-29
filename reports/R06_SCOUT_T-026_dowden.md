# T-026 SCOUT: Dowden JGT 2016 / arXiv:1512.04385 primary-text fetch

- Task: T-026 / R06-SCOUT-T-026
- Agent: SCOUT
- Checked: 2026-11-29 06:44:46 CST (Asia/Shanghai)
- Result: **PRIMARY_FETCHED_AND_APPENDED**
- External brain: not called
- T-011 / T-012: not touched
- T-021 PC1–PC4: not locked (left to REFEREE T-024)

## 1. Primary file

The official arXiv PDF was obtained and saved.

- Fetch URL: https://arxiv.org/pdf/1512.04385
- HTTP 200, `Content-Type: application/pdf`, 221140 bytes, magic `%PDF-1.4`, 20 pages
- Local path: `/workspace/erdos64_workspace/papers/dowden.pdf`
- SHA-256: `1a2edf5e731a6ee4227811d43eaf5017da0a5220e76e6466cd71174335e9cacf`
- Also saved: `papers/dowden.txt` (pdftotext -layout), `papers/dowden_abs.html` (https://arxiv.org/abs/1512.04385, HTTP 200), `papers/dowden_arxiv_api.xml` (https://export.arxiv.org/api/query?id_list=1512.04385, HTTP 200)

arXiv API metadata (only v1 listed):

- Title: Extremal C4-free/C5-free planar graphs
- Author: Chris Dowden
- id: http://arxiv.org/abs/1512.04385v1
- published / updated: 2015-12-14T16:16:24Z
- primary category: math.CO

The PDF title page and `pdfinfo` CreationDate / ModDate read **August 7, 2018**, while the API still lists a single v1 dated 2015-12-14. This is recorded as a file-metadata fact, not as a new arXiv version.

## 2. Published bibliographic record (VOR PDF not in hand)

The Journal of Graph Theory version-of-record PDF was **not** obtained. Wiley Online Library returned HTTP 403 (Cloudflare challenge) for:

- https://onlinelibrary.wiley.com/doi/10.1002/jgt.21991
- https://onlinelibrary.wiley.com/doi/pdf/10.1002/jgt.21991
- https://onlinelibrary.wiley.com/doi/pdfdirect/10.1002/jgt.21991
- https://onlinelibrary.wiley.com/doi/epdf/10.1002/jgt.21991

Unpaywall (`https://api.unpaywall.org/v2/10.1002/jgt.21991`) reports `is_oa: true`, `oa_status: green`, and the best OA location is this same arXiv submittedVersion (`https://arxiv.org/pdf/1512.04385`).

Bibliographic data were taken from the Crossref work record `https://api.crossref.org/works/10.1002/jgt.21991` (HTTP 200) and are consistent with the Wiley landing-page snippet from web search:

- Chris Dowden, “Extremal C4-Free/C5-Free Planar Graphs,” *Journal of Graph Theory* **83**(3) (November 2016), 213–230
- DOI: [10.1002/jgt.21991](https://doi.org/10.1002/jgt.21991)
- published-online: 2015-09-21; published-print: 2016-11
- publisher: Wiley; ISSN (print, as given by Crossref): 0364-9024

A TU Graz author publications page (`https://www.math.tugraz.at/~dowden/publications.html`) was attempted but failed (TLS unexpected EOF); it is not used as a source.

## 3. Theorem 2, as read in the saved arXiv PDF

Definition 1 (page 2 of `papers/dowden.pdf`) defines *H-free* as “does not contain H as a subgraph (whether induced or not)” and defines `ex_P(n, H)` as the maximum number of edges possible in a planar H-free graph on n vertices.

**Theorem 2** (statement on page 2; proof continues onto page 3):

> ex_P(n, C_4) ≤ 15/7 (n − 2) for all n ≥ 4.

Equivalently: every planar C_4-free graph on n ≥ 4 vertices has at most 15(n − 2)/7 edges, i.e. m ≤ 15(n − 2)/7.

The proof (pages 2–3) is the standard Euler / face-handshaking argument written for a connected plane graph: no 4-faces, and no edge lies in two triangular faces when n ≥ 4 (else a C_4 is created), whence f ≤ (8/7) e and n − 2 = e − f ≥ (1/7) e.

**Theorem 3** of the same text (not separately locked as a computational bound) states tightness:

> ex_P(n, C_4) = 15/7 (n − 2) for n ≡ 30 (mod 70).

The icosidodecahedron is given as a 30-vertex example.

Because the JGT VOR PDF was not in hand, theorem numbering and wording are locked from the arXiv PDF, not from a line-check of the printed journal pages. The arXiv abstract states the same C_4 bound.

## 4. Registry action

`literature_registry.json` was updated **append-only**:

- one new `proven_special_cases` entry (Dowden Theorem 2), `claim_status`: `LOCKED_FROM_PRIMARY_TEXT`
- one new `literature_entries` item, `id`: `dowden-2016`
- a `post_lock_appends` audit record for T-026

Unchanged, by byte-level comparison against a pre-append snapshot:

- `updated_utc` remains `2026-11-28T15:26:46Z` (T-001 lock stamp)
- `task_id` remains `T-001`
- `last_refresh` (T-022) and `problem_status`
- all previously locked computational bounds, special cases, literature entries, tonight gaps, withdrawn claims, Liu–Montgomery boundary, and 2024–2026 AI/computational notes

This is a **citation of a published theorem**, not a theorem of this project, and not a claim that the Erdős–Gyárfás conjecture is settled for planar graphs.

## 5. Caveats for ORCH / REFEREE (not locked as team lemmas)

- For 3-regular graphs, 3n/2 ≤ 15(n − 2)/7 holds for all n ≥ 7, so the edge bound is **vacuous on cubic instances**.
- T-021 PC1–PC4 are not locked in this task. REFEREE T-024 remains responsible for the citation/application verdict.
- T-011 and T-012 were not modified. The bound must not be encoded into the running non-planar n=60 job.
- An earlier related bound sometimes attributed to Wang–Lih (2007) was mentioned in T-021; that paper was not fetched here and is **not** locked.

## 6. URLs tried

| URL | Result |
|---|---|
| https://arxiv.org/pdf/1512.04385 | HTTP 200, PDF saved |
| https://arxiv.org/abs/1512.04385 | HTTP 200, HTML saved |
| https://export.arxiv.org/api/query?id_list=1512.04385 | HTTP 200, Atom XML saved |
| https://api.crossref.org/works/10.1002/jgt.21991 | HTTP 200, bibliographic record |
| https://api.unpaywall.org/v2/10.1002/jgt.21991?email=scout@local.test | HTTP 200, green OA = arXiv PDF |
| https://doi.org/10.1002/jgt.21991 | record via Crossref (Wiley landing 403) |
| https://onlinelibrary.wiley.com/doi/10.1002/jgt.21991 and pdf / pdfdirect / epdf | HTTP 403, VOR not obtained |
| https://www.math.tugraz.at/~dowden/publications.html | TLS failure, not used |
