# Process Capability Profile Table (Template — Lim)

How to fill: run `python scripts/spice_check.py` after filling `data/spice_pa_scores.csv`. Paste verified numbers below; never copy `--demo` outputs into the final report.

## Table 1A — Process Attribute (PA) Rating Evidence Detail (put full detail in section or compact appendix)
| Process Area (PA ID) | Process Attribute | Achievement % | N/P/L/F Rating | Evidence Summary (quote / fact) | Source ID(s) | Confidence |
|---|---|---:|---|---|---|---|
| REQM — Requirements Management | PA 1.1 Process Performance | [FILL] | [N/P/L/F] | [FILL from public source] | S01 | [H/M/L] |
| REQM — Requirements Management | PA 2.1 Performance Management | [FILL] | | | | |
| REQM — Requirements Management | PA 2.2 Work Product Management | [FILL] | | | | |
| [repeat for PP, PMC, CM, PPQA, MA, VER, VAL, OPD, OT — 10 PAs x 3–4 attributes] | | | | | | |

## Table 1B — Summary Process Capability Profile Table (main table for body text)
| PA ID | Process Area | CMMI-DEV v1.3 Mapping | Current Capability Level (via Step-Up) | Target Capability Level | Key Evidence (Source IDs) | Maturity Gap | Confidence |
|---|---|---|---|---|---|---|---|
| REQM | Requirements Management | Requirements Management (CMMI L2) | [L0–L3] | L2 | [S..] | [Gap] | [H/M/L] |
| PP | Project Planning | Project Planning (CMMI L2) | | L2 | | | |
| PMC | Project Monitoring and Control | Project Monitoring and Control (CMMI L2) | | L2 | | | |
| CM | Configuration Management | Configuration Management (CMMI L2) | | L2 | | | |
| PPQA | Process and Product Quality Assurance | Process and Product Quality Assurance (CMMI L2) | | L2 | | | |
| MA | Measurement and Analysis | Measurement and Analysis (CMMI L2) | | L2 | | | |
| VER | Verification | Verification (CMMI L3) | | L2 / L3 (justify) | | | |
| VAL | Validation | Validation (CMMI L3) | | L2 / L3 (justify) | | | |
| OPD | Organizational Process Definition | Organizational Process Definition (CMMI L3) | | L3 (stretch) | | | |
| OT | Organizational Training | Organizational Training (CMMI L3) | | L3 (stretch) | | | |

Insert figure here: `outputs/spice_profile_chart.svg` (Figure: Current vs Target Process Capability Profile).
Explain in 1 paragraph why target levels are set this way (e.g., target Level 2 for project-level execution PAs first per Report 1's hybrid tailoring, then Level 3 OPD/OT for organization-wide standardization — cite Week 10 staged CMMI Level 2 / Level 3 logic).
