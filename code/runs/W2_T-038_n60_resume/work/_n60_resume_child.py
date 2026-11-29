import json, sys
sys.path.insert(0, '/workspace/erdos64_workspace/code/runs/W2_T-038_n60_resume')
sys.path.insert(0, '/workspace/erdos64_workspace/code')
from pathlib import Path
from resume_cegar import run_cegar_resume
timeout = float(sys.argv[1])
workdir = Path(sys.argv[2])
json_out = Path(sys.argv[3])
max_models = int(sys.argv[4])
export_proof = sys.argv[5] == '1'
check_proof = sys.argv[6] == '1'
bundle = json.loads(Path(sys.argv[7]).read_text(encoding='utf-8'))
rec = run_cegar_resume(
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
    initial_blocked_cycles=bundle['cycles'],
    reconstruction_meta=bundle.get('meta'),
)
json_out.write_text(json.dumps(rec, ensure_ascii=False, indent=2, default=str) + '\n')
if rec.get('certified_candidate') or rec.get('status') == 'SAT_CERTIFIED_CANDIDATE':
    dest = Path('/workspace/erdos64_workspace/candidates') / 'candidate_counterexample_cubic_bipartite_n60_W2_T-038.json'
    dest.write_text(json.dumps(rec.get('certified_candidate'), indent=2, default=str) + '\n')
    rec['candidates_frozen_path'] = str(dest)
    json_out.write_text(json.dumps(rec, ensure_ascii=False, indent=2, default=str) + '\n')
print(json.dumps({
    'solver_status': rec.get('solver_status'),
    'status': rec.get('status'),
    'treated_timeout_as_unsat': rec.get('treated_timeout_as_unsat', False),
    'blocking_clauses_added': rec.get('blocking_clauses_added'),
    'preloaded_blocking_clauses': rec.get('preloaded_blocking_clauses'),
    'proof_verified': (rec.get('proof_export') or {}).get('verified'),
    'certified_candidate': rec.get('status') == 'SAT_CERTIFIED_CANDIDATE',
    'candidates_frozen_path': rec.get('candidates_frozen_path'),
}))
