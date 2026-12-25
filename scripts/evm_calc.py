#!/usr/bin/env python3
"""Agile EVM calculator and SVG chart generator (standard library only).

Inputs:  data/evm_sprints.csv with columns: sprint,pv_rm,ev_rm,ac_rm
         (incremental Planned Value, Earned Value and Actual Cost per sprint, in RM).
Outputs: outputs/evm_results.csv, outputs/evm_summary.md,
         outputs/burnup_chart.svg, outputs/burndown_chart.svg

Formulas (Week 12 slides):
  SV = EV - PV, CV = EV - AC, SPI = EV / PV, CPI = EV / AC
  EAC = BAC / CPI (cost forecasting bridge mentioned in Week 12 CPI notes)

NOTE: The bundled CSV is a clearly labelled MODELED scenario for the proposed
Vialing SPI pilot. It is NOT actual internal company accounting data.
"""
from __future__ import annotations

import argparse
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def fmt_rm(v: float) -> str:
    return f"{v:,.2f}"


def make_svg_chart(series, title, y_label, out_path, y_max_override=None):
    """Draw a simple multi-line SVG chart with pure Python (no matplotlib needed).

    series: list of (label, color_hex, [(x_index, y_value), ...]) where first point is x=0 baseline.
    """
    w, h = 860, 500
    left, right, top, bottom = 90, 40, 60, 80
    pw, ph = w - left - right, h - top - bottom
    max_x = max(x for _, _, pts in series for x, _ in pts)
    raw_max = max(y for _, _, pts in series for _, y in pts)
    y_max = y_max_override or (raw_max * 1.12 if raw_max else 1)
    max_x = max(max_x, 1)

    def sx(x):
        return left + (x / max_x) * pw

    def sy(y):
        return top + ph - (y / y_max) * ph

    lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" font-family="Arial, sans-serif">',
        f'<rect width="{w}" height="{h}" fill="#ffffff"/>',
        f'<text x="{w/2:.0f}" y="32" text-anchor="middle" font-size="18" font-weight="bold" fill="#1f2937">{title}</text>',
    ]
    # Grid and y ticks
    for i in range(6):
        val = y_max * i / 5
        yy = sy(val)
        lines.append(f'<line x1="{left}" y1="{yy:.1f}" x2="{left+pw}" y2="{yy:.1f}" stroke="#e5e7eb" stroke-width="1"/>')
        lines.append(f'<text x="{left-10}" y="{yy+4:.1f}" text-anchor="end" font-size="12" fill="#374151">{val:,.0f}</text>')
    # X ticks (0..max_x)
    for x in range(int(max_x) + 1):
        xx = sx(x)
        label = "Start" if x == 0 else f"S{x}"
        lines.append(f'<line x1="{xx:.1f}" y1="{top+ph}" x2="{xx:.1f}" y2="{top+ph+5}" stroke="#374151"/>')
        lines.append(f'<text x="{xx:.1f}" y="{top+ph+22}" text-anchor="middle" font-size="12" fill="#374151">{label}</text>')
    # Axes
    lines.append(f'<line x1="{left}" y1="{top}" x2="{left}" y2="{top+ph}" stroke="#111827" stroke-width="2"/>')
    lines.append(f'<line x1="{left}" y1="{top+ph}" x2="{left+pw}" y2="{top+ph}" stroke="#111827" stroke-width="2"/>')
    lines.append(f'<text x="24" y="{top+ph/2:.0f}" text-anchor="middle" font-size="13" fill="#111827" transform="rotate(-90 24 {top+ph/2:.0f})">{y_label}</text>')
    lines.append(f'<text x="{left+pw/2:.0f}" y="{h-12}" text-anchor="middle" font-size="13" fill="#111827">Iteration / Sprint</text>')
    # Series polylines + legend
    for idx, (label, color, pts) in enumerate(series):
        coords = " ".join(f"{sx(x):.1f},{sy(y):.1f}" for x, y in pts)
        lines.append(f'<polyline points="{coords}" fill="none" stroke="{color}" stroke-width="3"/>')
        for x, y in pts[1:]:
            lines.append(f'<circle cx="{sx(x):.1f}" cy="{sy(y):.1f}" r="4" fill="{color}"/>')
        lx, ly = left + 20 + idx * 250, top - 14
        lines.append(f'<rect x="{lx}" y="{ly-10}" width="18" height="4" fill="{color}"/>')
        lines.append(f'<text x="{lx+24}" y="{ly}" font-size="13" fill="#111827">{label}</text>')
    lines.append("</svg>")
    out_path.write_text("\n".join(lines), encoding="utf-8")


def main() -> int:
    ap = argparse.ArgumentParser(description="Compute Agile EVM metrics and generate Burn-Up / Burn-Down SVG charts.")
    ap.add_argument("--input", type=Path, default=ROOT / "data" / "evm_sprints.csv")
    ap.add_argument("--out-dir", type=Path, default=ROOT / "outputs")
    args = ap.parse_args()
    args.out_dir.mkdir(parents=True, exist_ok=True)

    rows = []
    with args.input.open(newline="", encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            rows.append((r["sprint"].strip(), float(r["pv_rm"]), float(r["ev_rm"]), float(r["ac_rm"])))
    if not rows:
        print("No EVM rows found.")
        return 2

    cum_pv = cum_ev = cum_ac = 0.0
    results = []
    for name, pv, ev, ac in rows:
        cum_pv += pv
        cum_ev += ev
        cum_ac += ac
        sv = cum_ev - cum_pv
        cv = cum_ev - cum_ac
        spi = cum_ev / cum_pv if cum_pv else 0.0
        cpi = cum_ev / cum_ac if cum_ac else 0.0
        s_status = "AHEAD" if sv > 0 else ("BEHIND" if sv < 0 else "ON_SCHEDULE")
        c_status = "UNDER_BUDGET" if cv > 0 else ("OVER_BUDGET" if cv < 0 else "ON_BUDGET")
        results.append({
            "sprint": name, "pv": cum_pv, "ev": cum_ev, "ac": cum_ac,
            "sv": sv, "cv": cv, "spi": spi, "cpi": cpi,
            "schedule_status": s_status, "cost_status": c_status,
        })

    bac = sum(r[1] for r in rows)
    final = results[-1]
    eac = bac / final["cpi"] if final["cpi"] else 0.0
    etc = eac - final["ac"]

    out_csv = args.out_dir / "evm_results.csv"
    with out_csv.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["sprint", "cum_pv_rm", "cum_ev_rm", "cum_ac_rm", "sv_rm", "cv_rm", "spi", "cpi", "schedule_status", "cost_status"])
        for r in results:
            w.writerow([r["sprint"], f"{r['pv']:.2f}", f"{r['ev']:.2f}", f"{r['ac']:.2f}",
                        f"{r['sv']:.2f}", f"{r['cv']:.2f}", f"{r['spi']:.4f}", f"{r['cpi']:.4f}",
                        r["schedule_status"], r["cost_status"]])

    # Burn-Up: cumulative PV, EV, AC (status date measured together, per Week 12 rule)
    burnup_series = [
        ("Planned Value (PV)", "#2563eb", [(0, 0.0)] + [(i + 1, r["pv"]) for i, r in enumerate(results)]),
        ("Earned Value (EV)", "#16a34a", [(0, 0.0)] + [(i + 1, r["ev"]) for i, r in enumerate(results)]),
        ("Actual Cost (AC)", "#d97706", [(0, 0.0)] + [(i + 1, r["ac"]) for i, r in enumerate(results)]),
    ]
    make_svg_chart(burnup_series, "Agile EVM Burn-Up Chart - Cumulative PV, EV and AC",
                   "Cumulative Value (RM)", args.out_dir / "burnup_chart.svg")

    # Burn-Down: remaining planned work vs remaining earned/completed value
    burndown_series = [
        ("Planned Remaining (BAC - PV)", "#2563eb", [(0, bac)] + [(i + 1, bac - r["pv"]) for i, r in enumerate(results)]),
        ("Actual Remaining (BAC - EV)", "#16a34a", [(0, bac)] + [(i + 1, bac - r["ev"]) for i, r in enumerate(results)]),
    ]
    make_svg_chart(burndown_series, "Agile EVM Burn-Down Chart - Remaining Planned vs Earned Value",
                   "Remaining Value (RM)", args.out_dir / "burndown_chart.svg")

    md = [
        "# Agile EVM Calculation Summary (Auto-generated)",
        "",
        "> Dataset basis: MODELED scenario for the proposed Vialing SPI pilot (unless replaced with verified data). "
        "All PV, EV and AC are measured in Malaysian Ringgit (RM) at the same Status Date each sprint, per Week 12 rules.",
        "",
        "## Formulas",
        "- `SV = EV - PV` (SV < 0 or SPI < 1.00 = behind schedule; SV > 0 or SPI > 1.00 = ahead)",
        "- `CV = EV - AC` (CV < 0 or CPI < 1.00 = over budget; CV > 0 or CPI > 1.00 = under budget)",
        "- `SPI = EV / PV`, `CPI = EV / AC`",
        "- `EAC = BAC / CPI` (forecast final cost assuming current cost efficiency continues)",
        "",
        "## Sprint-by-Sprint Table (Cumulative at Status Date)",
        "",
        "| Sprint | Cum PV (RM) | Cum EV (RM) | Cum AC (RM) | SV (RM) | CV (RM) | SPI | CPI | Interpretation |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---|",
    ]
    for r in results:
        interp = f"{r['schedule_status'].replace('_', ' ').title()} / {r['cost_status'].replace('_', ' ').title()}"
        md.append(f"| {r['sprint']} | {fmt_rm(r['pv'])} | {fmt_rm(r['ev'])} | {fmt_rm(r['ac'])} | "
                  f"{fmt_rm(r['sv'])} | {fmt_rm(r['cv'])} | {r['spi']:.2f} | {r['cpi']:.2f} | {interp} |")
    md += [
        "",
        "## Totals and Forecast",
        f"- Budget at Completion (BAC) = sum of planned PV = **RM {fmt_rm(bac)}** (cumulative PV at end of table = RM {fmt_rm(final['pv'])}).",
        f"- Final Status Date (S{len(results)}): EV = RM {fmt_rm(final['ev'])}, AC = RM {fmt_rm(final['ac'])}, SV = RM {fmt_rm(final['sv'])}, CV = RM {fmt_rm(final['cv'])}.",
        f"- Overall SPI = {final['spi']:.3f}, overall CPI = {final['cpi']:.3f}.",
        f"- Forecast Estimate at Completion (EAC = BAC / CPI) = **RM {fmt_rm(eac)}**; Estimate to Complete (ETC = EAC - AC) = **RM {fmt_rm(etc)}**.",
        "",
        "## Chart Files",
        "- Burn-Up chart (rubric Required): `outputs/burnup_chart.svg`",
        "- Burn-Down chart (brief alternative / bonus): `outputs/burndown_chart.svg`",
    ]
    (args.out_dir / "evm_summary.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print(f"OK: EVM computed for {len(results)} sprints. BAC=RM {fmt_rm(bac)}, EAC=RM {fmt_rm(eac)}. Outputs in {args.out_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
