# Task 1 — Software Process Assessment (25 marks / Owner: Lim Chin Jiek)

Rubric "Excellent" bar: **Rigorous CMMI/SPICE capability rating; precise gap analysis supported by clear company evidence.**

Files in this folder:
- `01-methodology-and-evidence.md` — how we assess (SPICE 2D + N-P-L-F + step-up), diagnostic framing, public-only evidence rules.
- `02-capability-profile.md` — Process Capability Profile Table (PA ratings, levels, targets, gaps) + chart reference.
- `03-gap-analysis.md` — detailed Gap Analysis (G1–G6) with bottlenecks, root causes, risks and source citations.

Workflow:
1. Fill `evidence/public-source-register.csv` with real public URLs and screenshots first (owner: Yusri, input from all).
2. For each row in `data/spice_pa_scores.csv`, assess the achievement % of PA 1.1, 2.1, 2.2, 3.1 based ONLY on cited evidence. Leave blank if evidence does not exist.
3. Run `python scripts/spice_check.py` (NOT `--demo`) to derive N/P/L/F ratings and capability levels with the step-up rule, and commit the generated `outputs/spice_capability_profile.md` and `spice_profile_chart.svg`.
4. Copy verified results into `02-capability-profile.md` and explain *why* each rating was given (quote evidence).

Target length in final report: ~5 pages (Section 2).
