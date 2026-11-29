import json, sys, time
from pysat.solvers import Cadical195
pigeons, holes = int(sys.argv[1]), int(sys.argv[2])
clauses = []
def v(p,h): return p*holes + h + 1
for p in range(pigeons):
    clauses.append([v(p,h) for h in range(holes)])
for h in range(holes):
    for p1 in range(pigeons):
        for p2 in range(p1+1, pigeons):
            clauses.append([-v(p1,h), -v(p2,h)])
t0 = time.perf_counter()
s = Cadical195(bootstrap_with=clauses)
raw = s.solve()
wall = time.perf_counter() - t0
s.delete()
if raw is True: status='SAT'
elif raw is False: status='UNSAT'
else: status='TIMEOUT'
print(json.dumps({'solver_status': status, 'raw': raw, 'wall_time_sec': wall}))
