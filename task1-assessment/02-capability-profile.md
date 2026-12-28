# Process Capability Profile — Vialing (SkyCMS)

Owner: Lim Chin Jiek (24304094) · Derived by `python scripts/spice_check.py` from `data/spice_pa_scores.csv` (DATA FILE VALUES, no `--demo`) · Access date for all sources: 28 Dec 2026.

**Reading note.** Achievement % is an evidence-capped analyst judgement anchored to the Week 9 N–P–L–F bands (N 0–15%, P 16–50%, L 51–85%, F 86–100%). Blank = no public evidence (`N/A`), and a fully blank PA is reported as `UNASSESSED` rather than padded. No attribute reaches F, so no PA passes the step-up gate to Level 2 — a deliberate, conservative result of the public-only protocol (§1.3 of `01-methodology-and-evidence.md`).

## Table 1A — Process Attribute (PA) Rating Evidence Detail

| Process Area (PA ID) | Process Attribute | Achievement % | N/P/L/F | Evidence Summary (quote / fact) | Source ID(s) | Confidence |
|---|---|---:|---|---|---|---|
| REQM — Requirements Management | PA 1.1 Process Performance | 60 | L | JD: "Gather and document business requirements including user stories, business rules, and process flows"; "facilitating requirements workshops and stakeholder sessions"; "Ensure all requirements are grounded in real system capability". Corroborated by a System Analyst role in the IT team (S06, S07). | S03; S06; S07 | MEDIUM |
| REQM | PA 2.1 Performance Management | 30 | P | Only the phrase "grounded in real system capability" hints at requirement validation; no public evidence of bidirectional traceability, change control or requirement status tracking. | S03; S06 | LOW |
| REQM | PA 2.2 Work Product Management | 25 | P | Product-level revision control exists for institutional rules (S04) and the rules engine is configuration-driven (S01); no evidence that requirements work products are baselined or version-controlled. | S01; S04 | LOW |
| REQM | PA 3.1 Process Definition | — | N/A | No public organisational requirements process asset or tailoring guideline. | — | LOW |
| PP — Project Planning | PA 1.1 Process Performance | 25 | P | Project Manager and System Analyst roles listed in third-party directories (S06, S07); no public planning artefacts (estimates, schedule, WBS, project plan). | S06; S07 | LOW |
| PP | PA 2.1 Performance Management | — | N/A | No public evidence. | — | LOW |
| PP | PA 2.2 Work Product Management | — | N/A | No public evidence. | — | LOW |
| PP | PA 3.1 Process Definition | — | N/A | No public evidence. | — | LOW |
| PMC — Project Monitoring and Control | PA 1.1 Process Performance | 20 | P | Individual skill tags "Jira" and "Ticket Operations" (S06); "traceable integration logs" (S04) is runtime product telemetry, not project monitoring. No progress-review or corrective-action evidence. | S06 | LOW |
| PMC | PA 2.1 Performance Management | — | N/A | No public evidence. | — | LOW |
| PMC | PA 2.2 Work Product Management | — | N/A | No public evidence. | — | LOW |
| PMC | PA 3.1 Process Definition | — | N/A | No public evidence. | — | LOW |
| CM — Configuration Management | PA 1.1 Process Performance | 40 | P | Individual skill tags GitHub, GitLab, "Version Control" (S06); product revision control applies to institutional rules, not to source code (S04). No branching or CI evidence. | S06; S04 | LOW |
| CM | PA 2.1 Performance Management | 20 | P | Version-control tooling exposure only; no baselines, change-control board or configuration-audit evidence public. | S06 | LOW |
| CM | PA 2.2 Work Product Management | 20 | P | Repositories likely exist (tooling tags) but no release/baseline records or traceable build artefacts are public. | S06; S04 | LOW |
| CM | PA 3.1 Process Definition | — | N/A | No public evidence. | — | LOW |
| PPQA — Process and Product Quality Assurance | PA 1.1 Process Performance | 55 | L | JD core focus: "software testing"; "opportunity to lead the quality standards of a flagship product" (S03). Dedicated Software Test Engineer and Software QA Tester roles in the IT team (S06, S07). | S03; S06; S07 | MEDIUM |
| PPQA | PA 2.1 Performance Management | 25 | P | QA ownership is stated, but no public evidence of objective evaluation records, non-conformance handling or independence from the author. | S03 | LOW |
| PPQA | PA 2.2 Work Product Management | 20 | P | Product "traceable audit logs" exist for data access (S04); no QA records or audit-trail work products are public. | S04 | LOW |
| PPQA | PA 3.1 Process Definition | — | N/A | No public evidence. | — | LOW |
| MA — Measurement and Analysis | PA 1.1 Process Performance | 15 | N | No public measurement objectives or process metrics; only product-level audit/integration logs (S04), which are operational telemetry, not process measurement. | S04 | LOW |
| MA | PA 2.1 Performance Management | — | N/A | No public evidence. | — | LOW |
| MA | PA 2.2 Work Product Management | — | N/A | No public evidence. | — | LOW |
| MA | PA 3.1 Process Definition | — | N/A | No public evidence. | — | LOW |
| VER — Verification | PA 1.1 Process Performance | 55 | L | JD core focus "software testing" (S03); dedicated Software Test Engineer / Software QA Tester roles (S06, S07); UAT sessions referenced (S03). | S03; S06; S07 | MEDIUM |
| VER | PA 2.1 Performance Management | 20 | P | Quality-standards ownership mentioned (S03); no verification planning, peer review or test-coverage evidence public. | S03 | LOW |
| VER | PA 2.2 Work Product Management | — | N/A | No public verification records. | — | LOW |
| VER | PA 3.1 Process Definition | — | N/A | No public evidence. | — | LOW |
| VAL — Validation | PA 1.1 Process Performance | 45 | P | UAT explicitly referenced: "occasional travel required for high-touch client engagements and UAT sessions" (S03); no planned validation objectives or acceptance criteria public. | S03 | MEDIUM |
| VAL | PA 2.1 Performance Management | — | N/A | No public evidence. | — | LOW |
| VAL | PA 2.2 Work Product Management | — | N/A | No public evidence. | — | LOW |
| VAL | PA 3.1 Process Definition | — | N/A | No public evidence. | — | LOW |
| OPD — Organizational Process Definition | PA 1.1 Process Performance | 30 | P | Vendor self-claim: "SkyCMS operates within an ISO/IEC 27001 certified Information Security Management System (ISMS)" whose scope includes "Secure System Development", governance, incident management and continuous improvement (S04). No process asset library or tailoring guidelines public. | S04; S01 | LOW |
| OPD | PA 2.1 Performance Management | — | N/A | No public evidence. | — | LOW |
| OPD | PA 2.2 Work Product Management | — | N/A | No public evidence. | — | LOW |
| OPD | PA 3.1 Process Definition | 20 | P | ISMS scope claims a documented secure-development process; no public process assets, EPG or standard process descriptions. | S04 | LOW |
| OT — Organizational Training | PA 1.1 Process Performance | — | N/A | No public evidence of internal engineering training. The Certified SkyAdmin programme (S01, S04) trains customer administrators, not Vialing engineers. | — | LOW |
| OT | PA 2.1 Performance Management | — | N/A | No public evidence. | — | LOW |
| OT | PA 2.2 Work Product Management | — | N/A | No public evidence. | — | LOW |
| OT | PA 3.1 Process Definition | — | N/A | No public evidence. | — | LOW |

## Table 1B — Summary Process Capability Profile Table

Current capability levels below are the verified output of `scripts/spice_check.py` (step-up rule applied; `outputs/spice_capability_profile.csv`). The script records the gap as `N/A` where step-up to Level 1 is not yet met; the "Maturity Gap" column expresses the same result as distance to target.

| PA ID | Process Area | CMMI-DEV v1.3 Mapping | Current Capability Level (via Step-Up) | Target Capability Level | Key Evidence (Source IDs) | Maturity Gap | Confidence |
|---|---|---|---|---|---|---:|---|
| REQM | Requirements Management | Requirements Management (CMMI L2) | **Level 1** | L2 | S03; S06; S07 | 1 level: PA 1.1=L, PA 2.1/2.2=P, PA 3.1 unassessed | MEDIUM |
| PP | Project Planning | Project Planning (CMMI L2) | 0 / Partial | L2 | S06; S07 | 2 levels: PA 1.1=P only, PA 2.x/3.1 unassessed | LOW |
| PMC | Project Monitoring and Control | Project Monitoring and Control (CMMI L2) | 0 / Partial | L2 | S06 | 2 levels: PA 1.1=P only, PA 2.x/3.1 unassessed | LOW |
| CM | Configuration Management | Configuration Management (CMMI L2) | 0 / Partial | L2 | S06; S04 | 2 levels: PA 1.1/2.1/2.2=P, PA 3.1 unassessed | LOW |
| PPQA | Process and Product Quality Assurance | Process and Product Quality Assurance (CMMI L2) | **Level 1** | L2 | S03; S06; S07 | 1 level: PA 1.1=L, PA 2.1/2.2=P, PA 3.1 unassessed | MEDIUM |
| MA | Measurement and Analysis | Measurement and Analysis (CMMI L2) | 0 / Partial | L2 | S04 | 2 levels: PA 1.1=N (15%), PA 2.x/3.1 unassessed | LOW |
| VER | Verification | Verification (CMMI L3) | **Level 1** | L2 | S03; S06; S07 | 1 level: PA 1.1=L, PA 2.1=P, PA 2.2/3.1 unassessed | MEDIUM |
| VAL | Validation | Validation (CMMI L3) | 0 / Partial | L2 | S03 | 2 levels: PA 1.1=P (45%), PA 2.x/3.1 unassessed | MEDIUM |
| OPD | Organizational Process Definition | Organizational Process Definition (CMMI L3) | 0 / Partial | L3 (stretch) | S04; S01 | 3 levels: PA 1.1=P, PA 3.1=P, PA 2.x unassessed | LOW |
| OT | Organizational Training | Organizational Training (CMMI L3) | UNASSESSED | L3 (stretch) | S01; S04 | 3 levels: no public evidence of internal engineering training | LOW |

![Figure 2.1 — Current vs Target Process Capability Profile](../outputs/spice_profile_chart.svg)

*Figure 2.1 — Current vs Target Process Capability Profile (generated by `scripts/spice_check.py`; source data `data/spice_pa_scores.csv`).*

### Why the target levels are set this way

The eight project-level process areas are targeted at **Level 2** because Report 1's hybrid tailoring (Section 6) already places planning, configuration, quality assurance and V&V at project level, and the Week 10 staged logic shows that organisation-wide definitions (Level 3) only pay off once project-level work is planned, monitored and baselined. Targeting Level 3 for REQM/VER/PPQA before PA 2.1/2.2 are satisfied would create documented processes that nobody measures. **OPD and OT are set at Level 3 as stretch targets** because the Week 11 Experience Factory / QIP logic and gap G6 (knowledge held as tacit staff memory) require organisation-level process assets and role-based training — the capability half of a sustainable improvement. VER and VAL are CMMI Level-3 process areas but are deliberately assessed at capability Level 2 here: the immediate priority is that verification/validation happens on every change and is managed (PA 2.1/2.2), not that a formal organisational verification process is defined.

### Key findings from the profile

1. **Three PAs reach Level 1** — REQM, VER and PPQA — each because PA 1.1 is rated L (51–85%) from the BA & QA job posting plus corroborating dedicated roles. These are the processes Vialing visibly *performs*.
2. **Six PAs sit at "0 / Partial"** (PP, PMC, CM, MA, VAL, OPD): some practice or role is visible (P), but step-up to Level 1 is not met because the Level-1 attribute is only partially evidenced or, for MA, not achieved (N, 15%).
3. **One PA is UNASSESSED** (OT): no public evidence of internal engineering training exists; the Certified SkyAdmin programme is customer enablement.
4. **Zero F ratings and zero Level-2 PAs.** No attribute has two independent public sources describing the practice in detail, so no PA can pass the step-up gate to Level 2. This is the evidence-capped result of the public-only protocol, and it identifies the dominant gap as much a *transparency and measurement* gap as a practice gap.
5. **The weakest evidenced PAs are MA (N), PMC, PP and CM** — all management disciplines that leave few public traces at a 10–30 person software firm, and precisely the areas Task 2–4 improvement packages (IP2, IP5, IP6) must make visible.
