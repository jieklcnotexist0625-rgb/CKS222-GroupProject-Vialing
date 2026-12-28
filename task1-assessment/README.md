# Task 1 — Software Process Assessment (25 marks / Owner: Lim Chin Jiek)

Rubric "Excellent" bar: **Rigorous CMMI/SPICE capability rating; precise gap analysis supported by clear company evidence.**

Status: **complete draft v1 (28 Dec 2026)** — ready for cross-review (Gabriel for G1–G6 wording, Yusri for evidence register).

Files in this folder:
- `01-methodology-and-evidence.md` — framework (SPICE 2D + N–P–L–F + step-up rule), diagnostic positioning, public-evidence protocol, confidence labels, validity threats.
- `02-capability-profile.md` — Table 1A (40 PA-attribute ratings with evidence), Table 1B (10-PA capability profile), Figure 2.1 chart, target-level justification and key findings.
- `03-gap-analysis.md` — Gap Analysis G1–G6 (bottlenecks, risks, root causes, evidence, IP links), prioritisation and the IDEAL Phase-1 verification checklist.

Data and generated outputs:
- Input: `data/spice_pa_scores.csv` (17 of 40 attributes rated; 23 left blank = no public evidence).
- Sources: `evidence/public-source-register.csv` (S01–S08, accessed 28 Dec 2026).
- Run: `python scripts/spice_check.py` → `outputs/spice_capability_profile.csv`, `.md`, `spice_profile_chart.svg`.

Result summary (verified script output):
- **Level 1**: REQM, PPQA, VER (PA 1.1 = L; step-up to L2 not met).
- **0 / Partial**: PP, PMC, CM, MA, VAL, OPD.
- **UNASSESSED**: OT.
- No F ratings → no Level-2 PA under the public-only protocol (evidence-capped, see methodology §1.3).
