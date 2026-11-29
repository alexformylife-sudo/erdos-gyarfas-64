# T-045 design task (do NOT run Exoo g420)

## Why
The pinned gold verifier `verifiers/independent_eg_verifier.py` always runs `find_cycle_dfs` and then `find_cycle_sat` (PySAT Cadical195 CNF) for every 2^k length. On Exoo g420 (n=420, 3-regular, 630 edges) that SAT path died with `std::bad_alloc` / Python `MemoryError` inside `find_cycle_sat` under `prlimit --as=900000000` (T-040, ~12s) and again under `prlimit --as=2147483648` (T-041, ~296s). Further SAT memory-wall retries are forbidden. We need a **low-memory exact** 2^k-cycle finder for later possible use on cubic n=420. **This task implements and unit-tests only. Do not run n=420. Do not load the g420 JSON in tests.**

## Must implement
Directory: `/workspace/erdos64_workspace/runs/g420_lowmem_exact/`

1. `lowmem_exact.py` — library + CLI.
   - Input: JSON with `n` and `edges` (list of [u,v], vertices 0..n-1), same as `code/cycle_detect.py`.
   - For each L in `{4,8,16,32,64,128,256}` with L <= n, decide existence of a **simple** undirected cycle of length L.
   - CLI: `--graph PATH --timeout SEC --seed INT --json-out PATH --lengths 4,8,...` (seed reserved; exact search ignores it except for logging). Support `--timeout 0` meaning no wall limit, still honor a memory budget.
   - Per length record: `{length, status, algorithm, witness, wall_time_sec, detail}` where status in SAT, UNSAT, INCONCLUSIVE.
   - Overall JSON must include `peak_rss_kb` from `resource.getrusage` (self and children if any), `as_limit_note`, `timed_out_or_incomplete_lengths`, `treated_timeout_as_unsat: false`.
   - Optional `--max-rss-kb` budget. If the search would exceed it, that length is INCONCLUSIVE, never UNSAT.
   - Graph may be cubic or non-cubic, δ may be anything; do not assume 3-regular for correctness. You may add a cubic-specialized search as an extra algorithm only if it is still exact on cubic input and is not used to declare UNSAT on non-cubic input unless the general algorithm also completed.

2. Algorithms to consider (choose and justify; implement at least one exact low-mem method per L):
   - C4: common-neighborhood bitset (two vertices with >=2 common neighbors), reconstruct a C4. This is exact.
   - L>=8: pruned DFS of simple paths of length L-1 closing to start, with lossless min-vertex (+ orientation) symmetry breaking, visited as an integer bitset or a 420-bit structure, O(n) / O(L) extra memory. Similar in spirit to `find_cycle_dfs` in the pinned verifier (bitmask DFS, start = min index, first_hop < last). You may reimplement; do not modify the verifier file.
   - Optional memory-capped MITM: existing `code/cycle_detect.py::find_even_cycle_mitm` **stores every** simple path of length L/2 in `buckets[end]`. That is a memory hazard for large L. If you use MITM, cap the bucket size and, on cap hit, either continue with DFS or return INCONCLUSIVE. Do not let it grow unbounded.
   - Bidirectional / meet-in-the-middle that does not materialize all paths is welcome if you can prove it is existence-lossless or else you must not return UNSAT from it alone.

3. `test_lowmem_exact.py` — actual unit tests, small graphs only.
   - Positive controls that must be SAT with a validated witness: C4=`cycle_graph(4)` or K4; C8 from cube Q3; C16 from cycle_graph(16); a cubic graph with a C8 and a C16 if easy to build; prism / utility K3,3 as applicable; Petersen (known girth 5, so C4 should be UNSAT; it has C8? Petersen has cycles of length 5,6,8,9,... — verify via second method, do not hard-code a wrong answer).
   - Negative / UNSAT controls only where a second independent exact method on n<=24 also says no: e.g. C4 on Petersen, C4 on cycle_graph(5), C8 on a graph whose second method says no.
   - Include at least one non-cubic δ>=3 graph and one non-regular graph.
   - Second method: a simple independent DFS enumerator you write in the test file OR `find_cycle_dfs` imported **read-only** from `verifiers/independent_eg_verifier.py` (do not copy SAT, do not call `verify()` which always runs SAT). Also acceptable: `code/cycle_detect.py` on n small enough that MITM cannot OOM (n<=24, L<=16 is fine).
   - If the two methods disagree, the test must FAIL. If the second method times out, that case is INCONCLUSIVE and must not be asserted as UNSAT.
   - Do not import or open `/workspace/erdos64_workspace/candidates/T-012/exoo_g420.json`.

4. Memory / CPU for the caller's test harness (the caller will wrap this; still document it):
   - Tests will run as: `taskset -c 6-7 prlimit --as=900000000 -- python test...`
   - Launch guard: if MemAvailable < 1500 MiB, do not launch.
   - Report peak RSS. A MemoryError or AS kill is INCONCLUSIVE, not UNSAT.

## Existing code the caller already has (do not modify these files)
- `code/cycle_detect.py`: C4 bitset; MITM storing all L/2 paths; min-vertex SB.
- `verifiers/independent_eg_verifier.py`: `find_cycle_dfs` (low-mem bitmask DFS, exact on completion) then always `find_cycle_sat` (forbidden here). `is_simple_cycle` helper exists. `power_of_two_lengths(n)` returns 4,8,... while L<=n.

## Honesty
A unit-test pass on small graphs does not say anything about g420 or the Erdős–Gyárfás conjecture. Do not claim the code has been run. Mark clearly that n=420 is out of scope for this task.

## Deliverable format
1. Design note (memory, time, lossless SB argument).
2. File ` /workspace/erdos64_workspace/runs/g420_lowmem_exact/lowmem_exact.py ` complete.
3. File ` /workspace/erdos64_workspace/runs/g420_lowmem_exact/test_lowmem_exact.py ` complete.
4. Exact command to run the tests.
