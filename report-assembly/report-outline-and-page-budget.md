# Final Report Structure, Page Budget and Rubric Cross-Walk (Max 30 Pages — Target 28)

Single PDF document. Appendices are NOT stated to be excluded from the 30-page cap — keep everything inside 28 pages to be safe.

## Rubric Discrepancies and Our Strategy (from brief review)
- Section 3 says Tasks 1–4 are 25 marks each (100 total). Section 5 rubric merges Task 2 & 3 into "SPI Part 1 & 2 (IDEAL / ReMo) = 40 marks", which totals 25 + 40 + 25 = 90.
- Strategy: include 4 clearly labeled report sections matching Section 3's 4 tasks (Task 1, Task 2, Task 3, Task 4), and make sure combined Task 2+Task 3 meets every "Excellent" cell in Section 5 ("Flawless IDEAL rollout; complete ReMo correlation matrix refined across all 4 analytical views"). Put a small traceability table on p.2 mapping report sections to brief tasks/rubric so any marker immediately finds each item.
- Similarly Part B1 header says 70 marks but rubric rows sum to 100 (Content 40, Formatting 30, Clear Presentation 10, All 5 on camera 20). Our video plan satisfies all four rows regardless.

## Section-by-Section Page Plan (28.0 pages total)
| Page Range | Report Section | Primary Writer | Key Tables / Figures Required by Rubric | Marks Target |
|---|---|---|---|---|
| p.1 | Cover Page | Lim (template) | USM cover title, Group table (names, matrics, USM emails), **unrestricted video share link** (test incognito), submission date, GitHub repo URL | Gate 1 & B1 |
| p.2 | Table of Contents + Brief Executive Summary & Rubric Cross-Walk | Yusri | Compact TOC + half-page summary linking Vialing gaps to SPI value | — |
| p.3–4 | 1.0 Introduction, Target Company Continuity, Evidence & Methodology | Lim + Yusri | Why Vialing (mandatory continuity from Assignment 1); public-only methodology; diagnostic vs SCAMPI Class A distinction; vendor claim vs internal-process distinction; 5-PA-area scope | Sets rigor |
| p.5–9 | **2.0 Task 1 — Software Process Assessment (SPICE)** | **Lim** | Table of 10 PAs & CMMI mapping; N–P–L–F rating scale & step-up rule statement; PA attribute evidence table; **Process Capability Profile Table**; Current-vs-Target bar/radar chart; **Gap Analysis Table (G1–G6)** with bottlenecks, risks & root causes | Task 1 (25) |
| p.10–14 | **3.0 Task 2 — Software Process Improvement Part 1** | **Gabriel** | IDEAL 5-phase Vialing rollout table + exit gates; PDCA integration table; ReMo finding input/output table; **ReMo 6×6 correlation matrix with row/col sums & priority ranks**; Cross-functional dependency matrix across **Design, Testing, QA, Project Planning** | Task 2 (25) + T2&T3 rubric |
| p.15–19 | **4.0 Task 3 — Software Process Improvement Part 2** | **Chiew** (+ Yusri tooling) | **4-View IP Refinement Matrix** (Organizational, Life Cycle, Assessment Model, Business Value — every IP in all 4 views!); Business Value ROI & Balanced Scorecard summary; **Implementation Roadmap** (12-month Gantt + stages); **Risk Mitigation Table**; **Kotter's 8 Steps** resistance table; Governance (CCB + QIP Experience Factory + 4 asset classes); concise Tooling Audit table | Task 3 (25) + T2&T3 4 views |
| p.20–25 | **5.0 Task 4 — Software and Software Process Measurement** | **Irwanshah (p.20–23.5) + Yusri (p.23.5–25)** | 5-tuple definitions for OG1 & OG2; **2-Goal / 4-Question / 6-Metric GQM Matrix** (with scales & decision criteria); **GQM Tree diagram**; Agile EVM scenario declaration, sprint table (PV, EV, AC, SV, CV, SPI, CPI), **Burn-Up chart** (+ Burn-Down chart), variance interpretation & EAC; **Matric-Numbered Sizing Algorithm** step-by-step (K seed → Defect Threshold → Sprint Velocity) + DRE pairing insight | Task 4 (25) |
| p.26 | 6.0 Conclusion & Closed-Loop Traceability | Lim | Summary mapping G1–G6 → IP1–IP6 → M1–M6 and target SPICE levels achieved in roadmap | Synthesis |
| p.27 | References (APA style) | All / Yusri compiles | Cite ISO 33000 / ISO 15504 standard, CMMI-DEV v1.3 SEI reference, Vialing website & LinkedIn (with access dates), Basili & Weiss (GQM), Kaplan & Norton (BSC), Kotter (8 steps), Deming/Shewhart (PDCA), Münch et al. (process tailoring/SPEM), Week 9–12 course slides (cite as unpublished course lecture slides, Universiti Sains Malaysia) | Academic rigor |
| p.28 | Appendix A — Gate 1 Git Commit Evidence | Yusri | Raw unedited `git log` / `shortlog` excerpt covering all 5 USM emails + GitHub Contributors screenshot + repo URL | Gate 1 |

## Pre-Export Integrity Checks (Yusri + Lim on 30 Dec)
- [ ] Page count in exported PDF is ≤ 30 pages (check actual PDF pages, not Word draft view).
- [ ] Every table figure has a number and caption; no orphan headings alone at page bottom; font size readable (body ~11–12pt, table text ≥ 9.5–10pt).
- [ ] All `achievement_pct` blanks from `data/spice_pa_scores.csv` resolved or explicitly marked UNASSESSED in profile table — zero leftover `--demo` values submitted!
- [ ] Every `G#`, `IP#`, `Q#`, `M#` matches across Sections 2, 3, 4, 5 (grep/search in PDF for G1..G6, IP1..IP6, M1..M6).
- [ ] Video share link on cover works in an **incognito** browser with no login prompt.
