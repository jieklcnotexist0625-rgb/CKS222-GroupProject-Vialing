#!/usr/bin/env python3
"""SPICE (ISO/IEC 15504 / 33000) N-P-L-F rating and step-up rule checker.

Standard library only.

Template input: data/spice_pa_scores.csv
  Columns: pa_id,pa_name,attr_id,level,achievement_pct,target_level,confidence,source_ids
  - level: capability level of the process attribute (1 = PA 1.1, 2 = PA 2.x, 3 = PA 3.x)
  - achievement_pct: assessed achievement percentage of the process attribute's
    base practices / work products / generic indicators. Leave BLANK when evidence
    is missing (script marks it UNASSESSED rather than guessing).
  - N-P-L-F mapping (Week 9 slides): N 0-15%, P 16-50%, L 51-85%, F 86-100%.
  - Step-up rule (strict Week 9 non-negotiable rule): to reach Capability Level N,
    all attributes at levels < N must be F, and level N attributes must be at least L.

Run with --demo to test using clearly labelled illustrative values (never submit
demo numbers without replacing them with your own evidence-backed assessments).
"""
from __future__ import annotations

import argparse
import csv
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

DEMO_PCT = {
    ("PP", "PA 1.1"): 92, ("PP", "PA 2.1"): 88, ("PP", "PA 2.2"): 60, ("PP", "PA 3.1"): 40,
    ("REQM", "PA 1.1"): 80, ("REQM", "PA 2.1"): 55, ("REQM", "PA 2.2"): 48, ("REQM", "PA 3.1"): 30,
    ("CM", "PA 1.1"): 65, ("CM", "PA 2.1"): 40, ("CM", "PA 2.2"): 35, ("CM", "PA 3.1"): 20,
    ("PPQA", "PA 1.1"): 52, ("PPQA", "PA 2.1"): 25, ("PPQA", "PA 2.2"): 20, ("PPQA", "PA 3.1"): 15,
    ("VER", "PA 1.1"): 70, ("VER", "PA 2.1"): 45, ("VER", "PA 2.2"): 30, ("VER", "PA 3.1"): 18,
}


def rating_from_pct(pct):
    if pct is None:
        return None
    if pct < 0 or pct > 100:
        raise ValueError(f"achievement_pct must be 0..100, got {pct}")
    if pct <= 15:
        return "N"
    if pct <= 50:
        return "P"
    if pct <= 85:
        return "L"
    return "F"


def capability_level(attrs, level_names=("PA 1.1", "PA 2.1", "PA 2.2", "PA 3.1", "PA 3.2")):
    """Return (current_capability_level:int|None, achieved_by_level:dict)."""
    by_level = defaultdict(list)
    missing = defaultdict(list)
    for a in attrs:
        lv = int(a["level"])
        r = rating_from_pct(a["_pct"])
        name = a["attr_id"].strip()
        if r is None:
            missing[lv].append(name)
        else:
            by_level[lv].append((name, r))

    achieved = {}
    current = None
    for target in (1, 2, 3):
        ok = True
        for lv in range(1, target + 1):
            if missing[lv] or not by_level[lv]:
                ok = False
                break
            need_f = (lv < target)
            for _, r in by_level[lv]:
                if need_f and r != "F":
                    ok = False
                    break
                if not need_f and r not in ("L", "F"):
                    ok = False
                    break
        achieved[target] = ok
        if ok:
            current = target
    return current, achieved


def main() -> int:
    ap = argparse.ArgumentParser(description="SPICE N-P-L-F and step-up rule checker")
    ap.add_argument("--input", type=Path, default=ROOT / "data" / "spice_pa_scores.csv")
    ap.add_argument("--out-dir", type=Path, default=ROOT / "outputs")
    ap.add_argument("--demo", action="store_true", help="Use illustrative demo percentages for attributes listed in --input")
    args = ap.parse_args()
    args.out_dir.mkdir(parents=True, exist_ok=True)

    rows = []
    with args.input.open(newline="", encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            raw = r.get("achievement_pct", "").strip()
            if args.demo:
                r["_pct"] = float(DEMO_PCT.get((r["pa_id"], r["attr_id"]), 55.0))
            else:
                r["_pct"] = float(raw) if raw else None
            rows.append(r)

    groups = defaultdict(list)
    meta = {}
    for r in rows:
        groups[r["pa_id"]].append(r)
        meta[r["pa_id"]] = (r["pa_name"], int(float(r.get("target_level") or 2)), r.get("confidence", ""), r.get("source_ids", ""))

    out_rows = []
    unassessed_count = 0
    for pa_id in sorted(groups):
        attrs = groups[pa_id]
        cur, by_lv = capability_level(attrs)
        pa_name, target, conf, src = meta[pa_id]
        if cur is None and (not args.demo):
            # Distinguish partial assessment from fully unassessed
            any_pct = any(a["_pct"] is not None for a in attrs)
            cur_str = "0 / Partial" if any_pct else "UNASSESSED"
            unassessed_count += 1 if not any_pct else 0
            gap_str = "N/A"
            numeric_cur = 0
        elif cur is None:
            cur_str = "0 (below L1 step-up)"
            gap_str = f"{target - 0} level(s)"
            numeric_cur = 0
        else:
            cur_str = f"Level {cur}"
            gap_str = f"{max(target - cur, 0)} level(s)" if cur < target else "Target met"
            numeric_cur = cur
        ratings_summary = "; ".join(f"{a['attr_id']}={rating_from_pct(a['_pct']) or 'N/A'}" for a in attrs)
        out_rows.append({
            "pa_id": pa_id, "pa_name": pa_name, "cur_str": cur_str, "numeric_cur": numeric_cur,
            "target": target, "gap": gap_str, "ratings": ratings_summary, "conf": conf, "src": src,
        })

    with (args.out_dir / "spice_capability_profile.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["pa_id", "pa_name", "current_capability_level", "target_capability_level", "capability_gap", "attribute_ratings", "confidence", "source_ids"])
        for r in out_rows:
            w.writerow([r["pa_id"], r["pa_name"], r["cur_str"], r["target"], r["gap"], r["ratings"], r["conf"], r["src"]])

    md = [
        "# Process Capability Profile (Auto-generated from N-P-L-F + Step-Up Rule)",
        "",
        f"Mode: {'DEMO VALUES - REPLACE BEFORE SUBMISSION' if args.demo else 'DATA FILE VALUES'}. "
        "Scale: N (0-15%), P (16-50%), L (51-85%), F (86-100%). "
        "Strict step-up rule: to reach Level N, all attributes at levels < N must be F and all Level N attributes must be at least L.",
        "",
        "| PA ID | Process Area | Attribute Ratings | Current Level | Target Level | Gap | Confidence | Source IDs |",
        "|---|---|---|---|---:|---|---|---|",
    ]
    for r in out_rows:
        md.append(f"| {r['pa_id']} | {r['pa_name']} | {r['ratings']} | {r['cur_str']} | {r['target']} | {r['gap']} | {r['conf'] or '-'} | {r['src'] or '-'} |")
    (args.out_dir / "spice_capability_profile.md").write_text("\n".join(md) + "\n", encoding="utf-8")

    # Bar chart comparing current vs target capability level per PA
    w, h = 900, max(360, len(out_rows) * 46 + 100)
    left, bar_max = 230, 500
    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" font-family="Arial, sans-serif">',
           f'<rect width="{w}" height="{h}" fill="#ffffff"/>',
           '<text x="450" y="28" text-anchor="middle" font-size="17" font-weight="bold">Process Capability Profile: Current vs Target Capability Level</text>',
           '<rect x="600" y="14" width="14" height="14" fill="#2563eb"/><text x="620" y="26" font-size="13">Current</text>',
           '<rect x="700" y="14" width="14" height="14" fill="#f59e0b"/><text x="720" y="26" font-size="13">Target</text>']
    for tick in range(5):
        xx = left + tick * 125
        svg.append(f'<line x1="{xx}" y1="42" x2="{xx}" y2="{h-35}" stroke="#e5e7eb"/>')
        svg.append(f'<text x="{xx}" y="{h-15}" text-anchor="middle" font-size="12">{tick}</text>')
    for i, r in enumerate(out_rows):
        y = 55 + i * 46
        svg.append(f'<text x="{left-10}" y="{y+20}" text-anchor="end" font-size="12">{r["pa_id"]} - {r["pa_name"][:18]}</text>')
        svg.append(f'<rect x="{left}" y="{y}" width="{r["numeric_cur"]*125}" height="16" fill="#2563eb"/>')
        svg.append(f'<rect x="{left}" y="{y+18}" width="{r["target"]*125}" height="16" fill="#f59e0b"/>')
        svg.append(f'<text x="{left + max(r["numeric_cur"], r["target"])*125 + 8}" y="{y+26}" font-size="11">{r["cur_str"]}</text>')
    svg.append("</svg>")
    (args.out_dir / "spice_profile_chart.svg").write_text("\n".join(svg), encoding="utf-8")

    print(f"OK: Processed {len(out_rows)} process areas ({unassessed_count} fully unassessed). Written to {args.out_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
