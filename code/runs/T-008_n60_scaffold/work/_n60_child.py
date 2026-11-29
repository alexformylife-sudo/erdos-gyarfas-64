import json, shutil, sys
sys.path.insert(0, '/workspace/erdos64_workspace/code')
from pathlib import Path
from cubic_bipartite_cegar import run_cegar
timeout = float(sys.argv[1])
workdir = Path(sys.argv[2])
json_out = Path(sys.argv[3])
max_models = int(sys.argv[4])
export_proof = sys.argv[5] == '1'
check_proof = sys.argv[6] == '1'
rec = run_cegar(
    n=60,
    forbid_c4=True,
    sb_pin_n0=True,
    timeout_sec=timeout,
    per_solve_timeout_sec=None,
    gold_sat_time_limit_sec=None,
    max_models=max_models,
    seed=0,
    workdir=workdir,
    allow_large_n=True,
    export_proof=export_proof,
    check_proof=check_proof,
    proof_stem='cegar_n60_forbidc4_sbpin_acc',
)
json_out.write_text(json.dumps(rec, ensure_ascii=False, indent=2, default=str) + '\n')
if rec.get('certified_candidate') or rec.get('status') == 'SAT_CERTIFIED_CANDIDATE':
    dest = Path('/workspace/erdos64_workspace/candidates') / 'candidate_counterexample_cubic_bipartite_n60.json'
    dest.write_text(json.dumps(rec.get('certified_candidate'), indent=2, default=str) + '\n')
    rec['candidates_frozen_path'] = str(dest)
    json_out.write_text(json.dumps(rec, ensure_ascii=False, indent=2, default=str) + '\n')
print(json.dumps({
    'solver_status': rec.get('solver_status'),
    'status': rec.get('status'),
    'treated_timeout_as_unsat': rec.get('treated_timeout_as_unsat', False),
    'blocking_clauses_added': rec.get('blocking_clauses_added'),
    'proof_verified': (rec.get('proof_export') or {}).get('verified'),
    'certified_candidate': rec.get('status') == 'SAT_CERTIFIED_CANDIDATE',
    'candidates_frozen_path': rec.get('candidates_frozen_path'),
}))
