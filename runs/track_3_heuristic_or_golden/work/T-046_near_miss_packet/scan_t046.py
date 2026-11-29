#!/usr/bin/env python3
"""T-046 read-only scan of Track 3 near_misses. Does not write into near_misses/.
Does not signal any PID. Not a CE search. cycle_detect profiles are not gold.
"""
import json, os, time, hashlib, shutil
from datetime import datetime, timezone, timedelta
from collections import Counter
from pathlib import Path

CST = timezone(timedelta(hours=8))
ROOT = Path("/workspace/erdos64_workspace")
NM = ROOT / "runs/track_3_heuristic_or_golden/work/near_misses"
OUT = ROOT / "runs/track_3_heuristic_or_golden/work/T-046_near_miss_packet"

def now_cst():
    return datetime.now(CST).strftime("%Y-%m-%d %H:%M:%S CST")

t0 = time.time()
sample_cst = now_cst()
names = os.listdir(NM)
json_names = [n for n in names if n.endswith(".json")]
exact_count = len(json_names)

hist_combo = Counter()
hist_len = Counter()
n_timeout = 0
timeout_hist = Counter()
scores = Counter()
n_err = 0
err_samples = []
preferred = []  # hits only L>=16, no 4, no 8
c8_only = []
c8_and_other = []
no_hits = []
incomplete = []
min_deg_hist = Counter()
n_hist = Counter()

for i, name in enumerate(json_names):
    p = NM / name
    try:
        with open(p, "r") as f:
            d = json.load(f)
    except Exception as e:
        n_err += 1
        if len(err_samples) < 5:
            err_samples.append({"file": name, "error": repr(e)})
        continue
    prof = d.get("cycle_profile_cycle_detect_not_gold") or {}
    hits = prof.get("hits") or []
    lens = sorted({int(h["length"]) for h in hits})
    to = prof.get("timed_out_lengths") or []
    hist_combo[tuple(lens)] += 1
    for L in lens:
        hist_len[L] += 1
    scores[prof.get("score")] += 1
    min_deg_hist[d.get("min_degree")] += 1
    n_hist[d.get("n")] += 1
    if to:
        n_timeout += 1
        timeout_hist[tuple(sorted(to))] += 1
        if len(incomplete) < 50:
            incomplete.append(name)
    info = {
        "file": name,
        "path": str(p),
        "hit_lengths": lens,
        "timed_out_lengths": to,
        "score": prof.get("score"),
        "sa_steps": d.get("sa_steps"),
        "n": d.get("n"),
        "min_degree": d.get("min_degree"),
        "n_edges": prof.get("n_edges"),
        "written_cst": d.get("written_cst"),
        "label": d.get("label"),
        "claim_level": d.get("claim_level"),
        "mtime": os.path.getmtime(p),
    }
    if not lens:
        if len(no_hits) < 20:
            no_hits.append(info)
    elif 4 not in lens and 8 not in lens and min(lens) >= 16:
        preferred.append(info)
    elif lens == [8]:
        c8_only.append(info)
    elif 8 in lens:
        c8_and_other.append(info)

scan_wall = time.time() - t0

# Select <=8. Prefer C16+ only, avoid C4/C8. Diversity by sa_steps / mtime.
preferred.sort(key=lambda x: (x["sa_steps"] if x["sa_steps"] is not None else -1, x["mtime"]))
selected = []

def take_spread(pool, k, label):
    if not pool or k <= 0:
        return []
    if len(pool) <= k:
        out = pool[:]
    else:
        # spread across sa_steps
        idxs = [int(i * (len(pool) - 1) / (k - 1)) for i in range(k)]
        seen = set()
        out = []
        for i in idxs:
            if i not in seen:
                seen.add(i)
                out.append(pool[i])
    for o in out:
        o = dict(o)
        o["packet_role"] = label
        selected.append(o)
    return out

n_pref = min(6, len(preferred))
take_spread(preferred, n_pref, "preferred_hits_avoid_C4_C8_only_C16_or_longer_STILL_NOT_A_CE")
# 1-2 C8 contrast
c8_only.sort(key=lambda x: (x["sa_steps"] if x["sa_steps"] is not None else -1, x["mtime"]))
n_c8 = min(2, 8 - len(selected), len(c8_only))
take_spread(c8_only, n_c8, "contrast_typical_C8_hit_STILL_NOT_A_CE")

packet_graphs = []
for i, s in enumerate(selected[:8], 1):
    src = Path(s["path"])
    dst = OUT / ("sample_%02d_%s" % (i, s["file"]))
    shutil.copy2(src, dst)
    d = json.loads(dst.read_text())
    prof = d["cycle_profile_cycle_detect_not_gold"]
    packet_graphs.append({
        "packet_index": i,
        "packet_role": s["packet_role"],
        "src_path": s["path"],
        "packet_path": str(dst),
        "sha256": hashlib.sha256(dst.read_bytes()).hexdigest(),
        "n": d["n"],
        "regular": d.get("regular"),
        "min_degree": d["min_degree"],
        "n_edges": len(d["edges"]),
        "sa_steps": d.get("sa_steps"),
        "seed": d.get("seed"),
        "written_cst": d.get("written_cst"),
        "src_label": d.get("label"),
        "src_claim_level": d.get("claim_level"),
        "src_note": d.get("note"),
        "cycle_profile_cycle_detect_not_gold": {
            "hit_lengths": s["hit_lengths"],
            "hits": prof.get("hits"),
            "timed_out_lengths": prof.get("timed_out_lengths"),
            "score": prof.get("score"),
        },
        "t046_label": "near_miss_not_a_counterexample; cycle_profile_cycle_detect_not_gold; not a CE; gold not implied.",
    })

def ckey(t):
    return ",".join(str(x) for x in t) if t else "(no recorded hits)"

manifest = {
    "task_id": "T-046",
    "sample_cst": sample_cst,
    "scan_finished_cst": now_cst(),
    "scan_wall_sec": round(scan_wall, 3),
    "near_miss_dir": str(NM),
    "exact_json_count_at_sample": exact_count,
    "orch_count_note": "ORCH said find *.json was ~96392 at 15:45 CST and still growing. This count is exact at sample_cst from one os.listdir.",
    "parse_errors": n_err,
    "parse_error_samples": err_samples,
    "n_histogram": {str(k): v for k, v in sorted(n_hist.items(), key=lambda kv: str(kv[0]))},
    "min_degree_histogram": {str(k): v for k, v in sorted(min_deg_hist.items(), key=lambda kv: str(kv[0]))},
    "recorded_hit_length_histogram_each_length_counted_once_per_graph": {str(k): v for k, v in sorted(hist_len.items())},
    "hit_length_set_histogram": {ckey(k): v for k, v in hist_combo.most_common()},
    "score_histogram": {str(k): v for k, v in sorted(scores.items(), key=lambda kv: str(kv[0]))},
    "n_graphs_with_timed_out_lengths": n_timeout,
    "timed_out_length_set_histogram": {ckey(k): v for k, v in timeout_hist.most_common(20)},
    "n_preferred_avoid_C4_C8_only_C16_or_longer": len(preferred),
    "n_c8_only": len(c8_only),
    "n_c8_and_other": len(c8_and_other),
    "n_no_recorded_hits_scanned_cap": len(no_hits),
    "preferred_pool_sa_steps_range": (
        [preferred[0]["sa_steps"], preferred[-1]["sa_steps"]] if preferred else None
    ),
    "selected": packet_graphs,
    "label": "All of these are heuristic near-misses from cycle_detect, not gold, not CEs, not bounds. Absence of a recorded C4/C8 hit is not a proof that C4/C8 is absent. Non-empty timed_out_lengths means the profile is incomplete.",
    "heuristic_not_signalled": True,
    "wrote_into_near_misses_dir": False,
}
(OUT / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n")
print(json.dumps({
    "sample_cst": sample_cst,
    "exact_count": exact_count,
    "scan_wall_sec": round(scan_wall, 3),
    "n_err": n_err,
    "hit_len_hist": dict(hist_len),
    "combo_top": hist_combo.most_common(15),
    "n_timeout": n_timeout,
    "n_pref": len(preferred),
    "n_c8_only": len(c8_only),
    "n_selected": len(packet_graphs),
    "selected_files": [(g["packet_index"], g["src_path"].split("/")[-1], g["cycle_profile_cycle_detect_not_gold"]["hit_lengths"], g["packet_role"][:20], g["sa_steps"]) for g in packet_graphs],
}, ensure_ascii=False, indent=2))
