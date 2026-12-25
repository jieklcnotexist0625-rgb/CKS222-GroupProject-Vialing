# IDEAL Framework and PDCA Integration (Gabriel)

## 3.1 IDEAL Model Lifecycle Tailored to Vialing (Table + short narrative per phase)
Do NOT write generic textbook definitions only — every cell must reference Vialing's SPICE baseline (Task 1) and SkyCMS context.

| IDEAL Phase | Vialing-Specific Activities | Key Inputs | Exit / Gate Deliverables | Owners (roles) | Timeline & Tools |
|---|---|---|---|---|---|
| 1. Initiating | Establish SPI business charter sponsored by CTO/Head of Engineering; define scope (SkyCMS release process + admissions/billing/MQA modules); communicate non-punitive improvement mandate (Kotter Step 1 urgency, Step 2 guiding coalition) | Task 1 capability profile, vendor domain pain context | Signed SPI Charter, CCB & steering committee formed, baseline communicated | Sponsor + Process Owner (Lim/Yusri governance style) | Month 0–1; Jira/Confluence |
| 2. Diagnosing | Consolidate Task 1 SPICE N-P-L-F findings (G1–G6); triangulate public evidence with internal pilot data collected during pilot setup; validate root causes with engineers via blameless retrospectives (Week 11) | Gap analysis G1–G6, source register | Validated Gap Register, root-cause analysis, prioritized findings | Assessment team + V&V lead | Month 1–2; Notion EPG / Miro |
| 3. Establishing | Formulate ReMo correlation matrix (Section 3.3) to select and prioritize candidate IPs (IP1–IP6); define target capability levels, GQM metrics and budget baseline (Task 4) | Prioritized ReMo recommendations, GQM goals | Approved SPI Roadmap, resourced IP plans, KPI targets, pilot sprint backlog | Steering committee + PMO | Month 2–3 |
| 4. Acting | Pilot selected IPs on ONE bounded SkyCMS increment (e.g., Admissions + Fee Eligibility Reconciliation release — links to Report 1 US-1 scope!); enact CI gates, RTM, PPQA audits and EVM tracking | IP packages, tailored SPEM EPG, training materials | Pilot release increments, CI gate reports, audit logs, sprint EVM & velocity records | Cross-functional pilot team | Month 3–6 (Sprints S1–S8 pilot) |
| 5. Learning | Measure pilot outcomes against Task 4 GQM targets and ReMo Business Value view; package reusable process assets into organizational Experience Factory (Week 11 QIP Steps 5–6: Analyze & Package); update SPICE ratings and standardize across SkyCMS teams | Pilot EVM results, DRE/DD metrics, retrospectives | Lessons-learned packages, updated SPICE capability profile, institutionalized EPG v2 | Experience Factory / QA lead | Month 6+ (repeating cycles) |

Explain explicitly in 1 paragraph why IDEAL is a lifecycle for SPI projects while PDCA is the operational loop executed *inside* Acting and Learning.

## 3.2 PDCA Cycle Integration (Table or PDCA figure)
| PDCA Stage | How It Operates in Vialing's SPI Pilot | Linked IDEAL Phase | Concrete Metric / Evidence (link to Task 4) |
|---|---|---|---|
| Plan | Identify process gap from SPICE profile, set GQM goal/quality target and baseline (DD, DRE, velocity, SV/CV) | Establishing (and Diagnosing) | Q1–Q4 targets; planned PV baseline; process change plan |
| Do | Implement improvement package on small scale (pilot 1–2 Scrum teams on SkyCMS admissions/billing) | Acting | Sprint completed SP, CI gate pass rate, peer review coverage |
| Check | Compare measured results against baseline & GQM decision criteria (e.g., DRE target, EVM SPI/CPI, DD threshold) | Acting / Learning | EV vs PV (SV, SPI), AC (CV, CPI), defect threshold check |
| Act | Standardize proven changes in SPEM EPG, retire ineffective rules, feed deviations into next PDCA cycle | Learning | Updated EPG version, packaged Experience Base asset |

PDCA/PDSA cycles connect naturally to Week 11 Shewhart/Deming evolution (Inspection → QC → QA → TQM) and Week 11 Continuous SPI (Agile Retrospectives as micro-QIP loops).
