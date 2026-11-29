# Supplementary data — "Small graphs without power-of-two cycles"

Graphs (graph6):
- g450_fixed.g6        corrected 450-vertex graph, no cycles of length 4/8/16/32 (Theorem on f(5))
- exoo_g450.g6         Exoo's G450 as specified (u on every chord) — CONTAINS 32-cycles
- exoo_g78_correct.g6  G78 (f(4) <= 78), valid orientation, verified
- exoo_g420.g6         G420, verified
- hoare272.g6          Hoare's girth-13 Cayley graph of AGL(1,17), reconstructed
- agl_*_g14.g6         girth-14 Cayley graphs of AGL(1,p), p = 23, 29, 31, 37

Certificates:
- certificate_n23_blocked_cycles.txt  the 770,552 blocked 8-cycles of the n=23 ladder level
  (re-run `python ladder.py 23 23` with this file renamed to ckpt_n23_8.txt to re-check;
  lower levels regenerate from scratch in seconds to minutes: `python sat_decide.py <n>`
  with lazy_lengths=(8,) as in ladder.py)

Scripts: egtools.py (exact cycle-length tests), sat_decide.py/ladder.py (Theorem A),
exoo_graphs.py/fix450.py (reconstructions and repair), gadget_design.py/design2.py
(window calculus, optimality of 78), gadget_lib.py/edge_gadgets.py/gadget_census2.py
(censuses), f6_construct.py/f6_lean.py/f6_direct.py/hoare.py/agl_girth.py (f(6) attempts),
route2_base.py (unavoidability of {4,6,10,12}), f5_exact.py (mixed gadgets), sa_hunt2.c (annealer).
Requirements: Python 3, python-sat, networkx, numpy; gcc for sa_hunt2.c.
Validate the toolkit first: `python test_egtools.py`.

## DRAT certification of Theorem A (independent of PySAT)

`drat_certify.py n` rebuilds the static CNF of level n — the base encoding
from `sat_decide.build_base` (the same code path as the search) plus every
blocked 8-cycle from that level's checkpoint — solves it once with a
standalone CaDiCaL with DRAT proof logging, and checks the proof with
drat-trim. `s VERIFIED` certifies unsatisfiability without trusting the
incremental search or the Python wrapper.

Build the tools (any C/C++ compiler; on MinGW the two glibc-only calls need
macros):
    gcc -O2 -static -Dgetc_unlocked=getc -o tools/drat-trim.exe drat-trim.c
    # CaDiCaL 2.1.3 (https://github.com/arminbiere/cadical, tag rel-2.1.3):
    g++ -O3 -static -DNDEBUG -DNBUILD -Dgetc_unlocked=getc -Dputc_unlocked=putc \
        -I. -Isrc $(ls src/*.cpp | grep -v mobical.cpp) -o tools/cadical.exe
(with a `build/build.hpp` defining VERSION, IDENTIFIER, COMPILER, FLAGS, DATE.)

Re-check a level: `python drat_certify.py 23` (regenerates the checkpoint by
re-running the search if absent; n=23 needs certificate_n23_blocked_cycles.txt
renamed to ckpt_n23_8.txt). Proof sizes grow ~2.3x per level: 5 KB at n=10,
214 MB at n=20, 1.2 GB at n=22.

Result (2026-08-25): levels n = 4..23 ALL VERIFIED by drat-trim (log: drat.log, drat23.log).
n=23: 800,757 clauses, 3.1 GB proof, CaDiCaL 54 min, drat-trim 74 min.
