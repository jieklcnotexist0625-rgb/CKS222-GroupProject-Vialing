#!/usr/bin/env python3
"""Matric-numbered Defect Threshold and Sprint Velocity baseline calculator.

IMPORTANT HONESTY NOTE (read before putting numbers in the report):
The Week 12 file supplied by the team is labelled "(LECTURE ONLY)" and does NOT
contain an official matric-numbered formula. Until your lecturer's tutorial/lab
formula is verified, this script implements a transparent, self-defined fallback
parameterization anchored on Week 12's published metrics and benchmarks:
  - Defect Density DD = Total Defects Found / Software Size (KLOC)
  - DRE = Pre-release Defects / (Pre-release + Post-release Defects) x 100%
  - Week 12 slide 24 benchmark: high-quality industrial code aims for < 1.0 defect/KLOC
  - Velocity = completed Story Points per sprint (Week 12 flow metrics slide)
Matric digits provide bounded adjustment factors so the calculation is explicitly
"matric-numbered", deterministic and reproducible. Label it clearly in the report
as a baseline model (or replace `compute_fallback` with the official formula once
confirmed by Dr. Azleena's tutorial/lab material).

Standard library only.
"""
from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path
from statistics import mean

ROOT = Path(__file__).resolve().parents[1]


def digit_sum(s: str) -> int:
    return sum(int(ch) for ch in s if ch.isdigit())


def main() -> int:
    ap = argparse.ArgumentParser(description="Matric-numbered defect threshold and sprint velocity calculator")
    ap.add_argument("--matric", type=str, default="", help="Optional single matric number, e.g. 24304094. Default uses group seed from all 5 matrics.")
    ap.add_argument("--config", type=Path, default=ROOT / "data" / "matric_parameters.json")
    ap.add_argument("--velocity-csv", type=Path, default=ROOT / "data" / "sprint_velocity.csv")
    ap.add_argument("--out-dir", type=Path, default=ROOT / "outputs")
    args = ap.parse_args()
    args.out_dir.mkdir(parents=True, exist_ok=True)

    cfg = json.loads(args.config.read_text(encoding="utf-8"))
    matrics = cfg["member_matrics"]
    seed_name = cfg.get("seed_member_name", "")

    if args.matric:
        K = digit_sum(args.matric)
        seed_desc = f"Single matric number {args.matric} (digit sum = {K})"
    elif cfg.get("seed_mode") == "lead_matric" and seed_name:
        m = matrics[seed_name]
        K = digit_sum(m)
        seed_desc = f"{seed_name} matric {m} digit sum K = {K}"
    else:
        last_two = {name: int(str(m)[-2:]) for name, m in matrics.items()}
        K = sum(last_two.values())
        seed_desc = "Group matric seed K = sum of last two digits of all 5 matrics = " + " + ".join(f"{v}" for v in last_two.values()) + f" = {K}"

    # Sprint history (modeled scenario unless replaced with verified team data)
    sprints = []
    with args.velocity_csv.open(newline="", encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            sprints.append({
                "sprint": r["sprint"],
                "planned_sp": float(r["planned_sp"]),
                "completed_sp": float(r["completed_sp"]),
                "defects_found": float(r["defects_found"]),
                "defects_escaped": float(r["defects_escaped"]),
                "kloc": float(r["kloc"]),
            })

    comp = [s["completed_sp"] for s in sprints]
    v_mean = mean(comp)
    v_sorted = sorted(comp)
    n = len(v_sorted)
    # Nearest-rank 25th percentile as a conservative floor
    p25_idx = max(0, int(0.25 * n) - 1) if n else 0
    v_p25 = v_sorted[p25_idx]

    tot_found = sum(s["defects_found"] for s in sprints)
    tot_esc = sum(s["defects_escaped"] for s in sprints)
    tot_kloc = sum(s["kloc"] for s in sprints)
    dre = (tot_found / (tot_found + tot_esc) * 100) if (tot_found + tot_esc) else 100.0
    hist_dd = (tot_found / tot_kloc) if tot_kloc else 0.0

    # Fallback matric-parameterized baseline anchored on Week 12 metrics/benchmark
    dd_benchmark = float(cfg.get("defect_density_benchmark_per_kloc", 1.0))
    alpha = 1.0 + (((K % 11) - 5) / 100.0)          # bounded +/-5% around benchmark
    beta = 1.0 + (((K % 7) - 3) / 100.0)            # bounded +/-3% around mean velocity
    dd_threshold = dd_benchmark * alpha
    target_kloc = float(cfg.get("target_release_size_kloc", 12.0))
    defect_budget = dd_threshold * target_kloc
    v_target = round(v_mean * beta, 1)

    results = {
        "mode": "SINGLE_MATRIC" if args.matric else "GROUP_MATRIC",
        "seed_description": seed_desc,
        "K": K,
        "K_mod_11": K % 11,
        "K_mod_7": K % 7,
        "alpha_defect_factor": round(alpha, 4),
        "beta_velocity_factor": round(beta, 4),
        "dd_benchmark_per_kloc": dd_benchmark,
        "defect_threshold_dd_per_kloc": round(dd_threshold, 4),
        "target_release_size_kloc": target_kloc,
        "max_allowable_defects_in_release": round(defect_budget, 2),
        "historical_mean_dd_per_kloc": round(hist_dd, 4),
        "historical_dre_pct": round(dre, 2),
        "sprint_velocity_mean_sp": round(v_mean, 2),
        "sprint_velocity_p25_floor_sp": v_p25,
        "sprint_velocity_target_sp": v_target,
        "input_sprints": sprints,
    }
    (args.out_dir / "matric_sizing_results.json").write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")

    md = f"""# Matric-Numbered Defect Threshold & Sprint Velocity Results (Auto-generated)

> **Method status:** {'Self-defined fallback parameterization anchored on Week 12 benchmarks (official formula not present in the supplied lecture-only PDF). Confirm with lecturer/tutorial notes before final submission, or replace formulas in `compute` section of `scripts/matric_sizing.py`.'} Sprint input data are a MODELED scenario unless replaced with verified historical team data.

## Step 1 — Derive Matric Seed `K`
- {seed_desc}

## Step 2 — Defect Threshold Calculation
- Week 12 benchmark baseline (`DD_base`) = **{dd_benchmark:.2f} defects / KLOC** (Week 12 slide 24 cites `< 1.0 bug/KLOC` prior to release for high-quality industrial code).
- Matric adjustment factor: `alpha = 1 + ((K mod 11) - 5) / 100`
  - `K mod 11 = {K % 11}` -> `alpha = 1 + ({K % 11} - 5)/100` = **{alpha:.2f}**
- **Defect Threshold** `DD_threshold = DD_base * alpha` = `{dd_benchmark:.2f} * {alpha:.2f}` = **{dd_threshold:.2f} defects / KLOC**
- For a target release of `{target_kloc:.1f} KLOC`, maximum allowable pre-release defect budget = `{dd_threshold:.2f} * {target_kloc:.1f}` = **{defect_budget:.2f} defects** (round down to **{int(defect_budget)} defects** for release gate pass/fail).
- Current modeled historical defect density = **{hist_dd:.2f} defects/KLOC** and Defect Removal Efficiency (DRE) = `pre / (pre + post)` = `{tot_found:.0f} / ({tot_found:.0f} + {tot_esc:.0f})` = **{dre:.2f}%**.

## Step 3 — Sprint Velocity Calculation
- Mean completed Story Points across {n} sprints = **{v_mean:.2f} SP/sprint** (25th-percentile conservative floor = **{v_p25:.1f} SP**).
- Matric capacity factor: `beta = 1 + ((K mod 7) - 3) / 100`
  - `K mod 7 = {K % 7}` -> `beta = 1 + ({K % 7} - 3)/100` = **{beta:.2f}**
- **Target Sprint Velocity** `V_target = round(V_mean * beta, 1)` = `{v_mean:.2f} * {beta:.2f}` = **{v_target:.1f} Story Points per sprint**.

## Sprint Input Data Used
| Sprint | Planned SP | Completed SP | Defects Found (pre-release) | Defects Escaped (post-release) | Size (KLOC) |
|---|---:|---:|---:|---:|---:|
"""
    for s in sprints:
        md += f"| {s['sprint']} | {s['planned_sp']:.0f} | {s['completed_sp']:.0f} | {s['defects_found']:.0f} | {s['defects_escaped']:.0f} | {s['kloc']:.1f} |\n"
    (args.out_dir / "matric_sizing_results.md").write_text(md, encoding="utf-8")
    print(f"OK: Defect threshold = {dd_threshold:.2f} defects/KLOC (budget {int(defect_budget)} defects @ {target_kloc} KLOC); Target velocity = {v_target:.1f} SP/sprint.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
