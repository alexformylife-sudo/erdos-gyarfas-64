# W2 T-039 SCOUT: literature-boundary refresh since T-036

- Task: T-039 / W2R1-SCOUT-T-039 (continues T-036; research_window 2)
- Agent: SCOUT
- Checked: 2026-11-29 12:35:24 CST (Asia/Shanghai) / 2026-11-29T04:35:24Z
- Window start: T-036 at 2026-11-29 10:31:08 CST (Asia/Shanghai) / 2026-11-29T02:31:08Z
- Result: **NO_MATERIAL_CHANGE**
- External brain: not called (`allow_external_brain: false`)
- `.env.secret`: not read
- Solvers: not started, not killed; T-011 / T-012 / T-020 artifacts not touched
- `reports/FINAL_REPORT.md`: not edited. sha256 still `97c0e8cf962056be488c99f38040d357aa5f1bb64f390d2213e1ccd3657c7c2f`
- `literature_registry.json`: not rewritten. sha256 still `74f583d223dcd3c1144d85a5cf0e95824f5f521e8fa37c76e1f75aadf4e8c964`; `updated_utc` still `2026-11-28T15:26:46Z`; `last_refresh` still T-022
- Optional supplement (not a lock): `literature_registry_w2_supplement.json`

## 1. Official page, history, forum

All three URLs returned HTTP 200, `cache-control: no-store`. Visible text of each page is **identical** to the T-036 HTML saved under `/tmp/t036/`. Raw HTML hashes differ only in Cloudflare `__cf_email__` / `__CF$cv$params` tokens, not in mathematical content.

| Check | Result this pass | vs T-036 |
|---|---|---|
| https://www.erdosproblems.com/64 | Still not marked Solved. Displayed prize **$1000**. Last edited **10 April 2026**. Proof expositions **(0)**. Comments **(3)**. Proof claims **(3)**. Recommended citation accessed **2026-11-29**. Status widget is JS-only; page HTML has no “Solved” label. The only “solved” sentence is still Liu–Montgomery for sufficiently large minimum/average degree, which does not settle δ≥3. | NO_MATERIAL_CHANGE |
| https://www.erdosproblems.com/history/64 | Exactly two dated snapshots: **2025-10-20 00:00:00** and **2026-04-10 07:13:03**. No 2026-11 snapshot. | NO_MATERIAL_CHANGE |
| https://www.erdosproblems.com/forum/thread/64 | Latest visible comment still **sallerk — 06:10 on 31 Aug 2026** (cubic bipartite n≤62 / CE≥64, generator caveat, AI disclosure). Earlier still jul059 26 Jul 2026 and Alfaiz 06 Dec 2025. Comments are not verified for correctness. “The ability to post new comments has been suspended.” | NO_MATERIAL_CHANGE |

**Problem status:** still open.

sallerk n≤62 / CE≥64 remains `FORUM_CLAIM`. Do not lock. The three “Proof claims” are still the same three forum comments, not refereed proofs.

## 2. arXiv

Registered IDs were re-queried via `https://export.arxiv.org/api/query?id_list=...`. **No new versions:**

| id | version | published | updated |
|---|---|---|---|
| 2010.15802 | v2 | 2020-10-29 | 2022-09-19 |
| 2410.22842 | v2 | 2024-10-30 | 2025-02-11 |
| 2508.19302 | v4 | 2025-08-25 | 2026-01-30 |
| 2605.22844 | v1 | 2026-05-13 | 2026-05-13 |
| 2608.02675 | v1 | 2026-08-02 | 2026-08-02 |
| 2609.04686 | v1 | 2026-09-04 | 2026-09-04 |
| 2609.28594 | v1 | 2026-09-23 | 2026-09-23 |
| 2610.26403 | v1 | 2026-10-19 | 2026-10-19 |
| 2611.05060 | v1 | 2026-11-03 | 2026-11-03 |
| 1403.5636 | v1 | 2014-03-22 | 2014-03-22 |
| 1512.04385 | v1 | 2015-12-14 | 2015-12-14 |
| 2611.30718 | v1 | 2026-11-23 | 2026-11-23 |

The last row is still the different Erdős–Gyárfás colouring problem on copies of K9/K12, not #64. Already logged in T-022/T-036.

Keyword searches (`all:Gyarfas`, `ti:Gyarfas`, `abs:Gyarfas`, `all:Erdos AND all:Gyarfas`, `all:"Erdos-Gyarfas"`, `all:"power of two" AND all:cycle`, `all:"cubic bipartite" AND all:cycle`, `all:Erdos AND all:cycle AND all:power`), sorted by `lastUpdatedDate`, found **no Problem #64 paper submitted or updated in the T-036 window**. Newest #64-related hits remain the already-registered preprints (Garcia 2609.04686, Tranquilli 2608.02675, Ducoffe–Dumitru 2609.28594, Burkhart 2611.05060, Culus 2610.26403).

Live `cat:math.CO` and `cat:cs.DM` newest-first listings still top out at **2026-11-25** (this check is Sunday 2026-11-29). arXiv date-range `submittedDate` queries continue to be rewritten by the API as quoted ranges and returned 0, same behaviour as T-036. No Window-2 #64 paper appeared in those newest lists.

## 3. GitHub

`commits?since=2026-11-29T02:31:08Z` returned **empty lists**:

- `sallerk/erdos-notes` — last push `2026-09-22T21:42:23Z`
- `lollipoll/erdos-gyarfas` — last push `2026-11-27T21:15:24Z` (commit `8e5caa4` “Release Paper 2 (paper2_clawfree)…”, plus `6f21787` Paper 1 planar on 2026-11-25). **Before T-001 and before this window.** The repo URL is already attached to `aixiv.261126.000002` in the registry. Do not lock these repo “theorems”; they stay under the existing `UNVERIFIED_AI_CLAIM` / do-not-drop-3-connectivity discipline. Not a Window-2 delta.
- `doublegate/Erdos_64` — last push `2026-11-03T16:34:38Z`; withdrawal stands.

## 4. Zenodo, aixiv, secondary pages

Already-tracked Zenodo records are unchanged since August 2026:

- `10.5281/zenodo.21190438` Balaji, updated 2026-08-10, revision 5
- `10.5281/zenodo.21762106` Tranquilli (concept 21695513), updated 2026-08-02, revision 3
- `10.5281/zenodo.22180583` Garcia, updated 2026-08-30, revision 3

Targeted Zenodo `mostrecent` searches for Gyarfas / Gyárfás / erdos-gyarfas found **no Erdős–Gyárfás record whose `updated` falls in the T-036 window**. Broad-search hits dated 2026-11-29 were unrelated (for example Erdős problem #7 covering systems).

`https://aixiv.org/` still **TLS unexpected EOF** this pass. `aixiv.261126.000002` stays `UNVERIFIED_AI_CLAIM` from T-001/T-022. Not a new fact.

`https://aixiv.online/problems/erdos-64` (HTTP 200): “Not resolved on aiXiv.” Results (5), newest **2026-10-19** (`aiXiv:2610.02041`, projective cubic, same topic as registered arXiv:2610.26403). No November 2026 item on that page. Not a Window-2 delta. Not locked.

`https://erdosproblems.ai/wiki/problems/extremal_graph_theory/E0064` (HTTP 200): page “Updated Oct 14”. Status still **Falsifiable** as Bloom’s open-problem label, not a solution. 17 claim pages; “None of the seventeen claims settles the question.” No 2026-11-29 update visible. Not a Window-2 delta.

Markström data page `http://abel.math.umu.se/~klasm/Data/cubicavoid.html` returned **HTTP 500** from this box this pass. **Not used.** The T-001 lock stands. This pass does **not** raise the cubic CE lower bound from 30. `n≤15` / `n≤28` remain author-reported as in the window-1 report.

## 5. Older public records not in the T-001 registry (NOT Window-2 deltas)

Found only because this pass searched Zenodo more broadly than the window filter. All four have Zenodo `created`/`updated` **before** 2026-11-29 10:31 CST. None is in `literature_registry.json`. Logged in `literature_registry_w2_supplement.json` as `PREPRINT_CLAIM` only. **Do not lock. Do not raise cubic CE from 30. Do not encode into n=60.**

1. **Zhang, Jianing**, *A 72-vertex lower bound for cubic bipartite counterexamples…*, Zenodo record `22728411` / concept `22728410`, DOI [10.5281/zenodo.22728411](https://doi.org/10.5281/zenodo.22728411). API created/updated/publication_date **2026-09-12**. Preprint. Abstract claims every cubic bipartite graph on ≤70 vertices has a C4, C8 or C16, hence CE≥72. Primary PDF not opened. A search-aggregator snippet said 2026-08-13; the API date 2026-09-12 is the one cited.
2. **Zhuge, Yihan**, *Reproducibility Artifact for a 70-Vertex Lower Bound…*, Zenodo [10.5281/zenodo.21981786](https://doi.org/10.5281/zenodo.21981786), software, **2026-08-17**. Accompanying-paper claim as given in the artifact description: n≤68 / CE≥70. Not opened beyond API/landing metadata.
3. **Callens, Xavier**, *A certified re-check … on at most 68 vertices … (not new; a witness-checked recomputation)*, Zenodo record `23846709` / concept `23846708`, DOI [10.5281/zenodo.23846709](https://doi.org/10.5281/zenodo.23846709), **2026-10-31**. Author explicitly says this is **not a new bound**. Triangle-rooted route at 62–68 depends on n(3,10)=70 via Exoo–Jajcay; arbitrary-root route does not. AI-agent audit, not human audit, per the abstract.
4. **Henry, Kias**, *Improved cubic graph constructions avoiding power-of-two cycle lengths*, Zenodo [10.5281/zenodo.23886386](https://doi.org/10.5281/zenodo.23886386), preprint v1.0, created **2026-11-02**, publication_date **2026-11-03**. Claims an explicit cubic graph on 370 vertices with no C4/C8/C16/C32, hence **f(5)≤370**, plus gadget bounds on f(k), and f(6)≤10522 contingent on a reported 702-vertex girth-16 cubic graph the author did not reconstruct. Abstract states it does **not** resolve the conjecture, is not peer-reviewed, and includes an explicit **64-cycle witness**. So this is an f(k) upper-bound construction, **not** an EG counterexample, and it does not move the cubic CE lower bound of 30.

These four **conflict with each other and with already-logged preprint/forum claims** on the cubic-bipartite frontier (Tranquilli n≤58/CE≥60, sallerk n≤62/CE≥64, Zhuge 70, Zhang 72, Callens 68 “not new”). SCOUT does not adjudicate them. They remain unverified public claims.

## 6. What must stay un-locked (restated, unchanged)

- Do not lock 2026 preprints, forum n≤62, or author-reported computations as team theorems.
- Do not raise the cubic CE lower bound from **30** on the basis of Markström N≤52 “未找到”, nor on the basis of any of the §5 records.
- `n≤15` (general δ≥3) and `n≤28` (cubic) remain author-reported Markström/Royle as in the window-1 report. Do not lock 17.
- Do not describe C1–C4, Theorem 2.3 after-q=2, Theorem 2.5 reconstruction, or PC1–PC4 as locked team theorems. This refresh did not re-litigate those write-ups and did not edit `FINAL_REPORT.md`.
- Read-only spot-check of the current `FINAL_REPORT.md` (sha256 `97c0e8cf…`): §2 now states Markström N≤52 as **未找到**, with the 3-connected qualifier and the “does not raise cubic CE from 30” caveat, matching the T-036 required fix. SCOUT did not make that edit.

## 7. What was not done

- No external-brain call; `.env.secret` not read.
- T-011, T-012, T-020 not modified, started, or killed.
- `literature_registry.json` not rewritten in place.
- `FINAL_REPORT.md` not edited.
- No citation invented. Every URL/DOI/arXiv id above was opened this pass (API, HTML, or both). Primary PDFs of the §5 Zenodo records were **not** opened; those entries are metadata-only `PREPRINT_CLAIM`.
- Dowden / Heckman–Krakovski / Liu–Montgomery locks unchanged.
