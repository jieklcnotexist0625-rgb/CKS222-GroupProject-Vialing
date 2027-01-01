# Task 1 — Assessment Methodology and Evidence Boundaries

Owner: Lim Chin Jiek (24304094) · Status: complete draft v1 for team review (28 Dec 2026)
Rubric bar (Task 1, 25 marks): *"Rigorous CMMI/SPICE capability rating; precise gap analysis supported by clear company evidence."*

## 1.1 Framework Chosen: ISO/IEC 15504 (SPICE) / ISO/IEC 33000 Process Capability Model

We assess Vialing (SkyCMS) with the **ISO/IEC 15504 (SPICE) two-dimensional process capability model** (Week 9), not with a single CMMI staged maturity level. SPICE separates the *process dimension* (which processes exist) from the *capability dimension* (how well each process is performed and managed). This separation matters for Vialing: public evidence shows role-level execution of requirements, testing and QA, but almost no evidence of organisation-level management or process definition. A single staged maturity number would hide that split; the SPICE profile exposes it process area by process area.

### Process dimension — 10 process areas

| # | SPICE PA ID | Process area | CMMI-DEV v1.3 mapping | Target capability level | Why it is in scope |
|---|---|---|---|---|---|
| 1 | REQM | Requirements Management | REQM (CMMI L2) | L2 | SkyCMS rules engine encodes institution-specific academic/financial rules; requirements discipline is the upstream control for scope drift (Report 1 §4–§6). |
| 2 | PP | Project Planning | PP (CMMI L2) | L2 | Multi-institution onboarding and delivery commitments require estimation and scheduling. |
| 3 | PMC | Project Monitoring and Control | PMC (CMMI L2) | L2 | Progress visibility is the precondition for any corrective action (links to G5). |
| 4 | CM | Configuration Management | CM (CMMI L2) | L2 | Multi-campus releases and rule configurations must be baselined; mirrors the UniNotify Iteration-4 integration risk (Report 1 §1.3). |
| 5 | PPQA | Process and Product Quality Assurance | PPQA (CMMI L2) | L2 | Independent quality evaluation and audit-trail evidence (MQA/PDPA context, S05/S08). |
| 6 | MA | Measurement and Analysis | MA (CMMI L2) | L2 | Without baselines, improvement claims cannot be verified (Week 12 GQM, Kelvin principle). |
| 7 | VER | Verification | VER (CMMI L3) | L2 | Verification and V&V gates are the core of Report 1's V-Model (Section 4). |
| 8 | VAL | Validation | VAL (CMMI L3) | L2 | UAT with institutions is the only publicly referenced acceptance activity (S03). |
| 9 | OPD | Organizational Process Definition | OPD (CMMI L3) | L3 (stretch) | Determines whether process knowledge survives staff turnover (Week 11 tacit vs explicit knowledge). |
| 10 | OT | Organizational Training | OT (CMMI L3) | L3 (stretch) | Role-based engineering training is the capability half of G6. |

**Selection justification.** The ten process areas cover the full delivery chain that campus-SaaS failures concentrate in: requirements (REQM), planning and control (PP, PMC), release integrity (CM), independent quality (PPQA), evidence-based management (MA), verification/validation (VER, VAL) and organisational capability (OPD, OT). Together they give one PA for every gap G1–G6 already frozen in `WORK_DIVISION.md`, so Task 2–4 traceability needs no new labels.

### Capability dimension — PA 1.1, PA 2.1, PA 2.2, PA 3.1

Capability levels 0–3 are assessed in detail with four process attributes: **PA 1.1 Process Performance** (L1), **PA 2.1 Performance Management** and **PA 2.2 Work Product Management** (L2), **PA 3.1 Process Definition** (L3). PA 3.2 Process Deployment is not separately scored: no public source can evidence deployment of a defined organisational process, so PA 3.1 is used as the single Level-3 gate. Levels 4–5 (quantitative management, optimisation) are out of scope — a public-evidence diagnostic cannot observe statistical process control or causal analysis inside Vialing, and the brief's improvement focus is on closing L2–L3 gaps.

### N–P–L–F rating scale (Week 9)

| Rating | Achievement band | Interpretation used in this assessment |
|---|---|---|
| **N** | 0–15% | Not achieved — no public evidence that the attribute's practices/work products exist. |
| **P** | 16–50% | Partially achieved — some practices or role responsibilities are publicly visible, but key practices/work products are not evidenced. |
| **L** | 51–85% | Largely achieved — at least one direct public statement of the practice plus a corroborating organisational artefact/role. |
| **F** | 86–100% | Fully achieved — two or more independent public sources describe the practice in detail. *No F rating is assigned in this assessment (see §1.3).* |

### Step-up rule (Week 9 — stated verbatim)

> "To reach Capability Level N, all process attributes at levels below N must be rated **F** (Fully Achieved), and the process attributes at Level N must be rated at least **L** (Largely Achieved). Level 1 requires PA 1.1 to be rated L or F."

**Worked example (REQM).** PA 1.1 = 60% (L), PA 2.1 = 30% (P), PA 2.2 = 25% (P) → Level 1 is achieved because PA 1.1 is L; Level 2 is **not** achieved because PA 1.1 is not F and PA 2.1/2.2 are not at least L. Current capability = **Level 1**. This is the rule applied by `scripts/spice_check.py` to every PA.

### Assessment procedure (reproducible)

1. Register every public source in `evidence/public-source-register.csv` (S01–S08, all accessed 28 Dec 2026).
2. For each of the 40 PA-attribute rows in `data/spice_pa_scores.csv`, assign an **achievement %** anchored to the N–P–L–F bands, with source IDs and a confidence label. A blank cell means **no public evidence** — the script marks it `N/A` and, if a whole PA is blank, `UNASSESSED` (never padded).
3. Run `python scripts/spice_check.py` (never `--demo`). The script converts % to N/P/L/F, applies the step-up rule and writes `outputs/spice_capability_profile.csv`, `outputs/spice_capability_profile.md` and `outputs/spice_profile_chart.svg`.
4. Transcribe the verified output into `02-capability-profile.md` and justify each rating against quoted evidence.

Achievement % is an analyst judgement of the extent to which the attribute's practices/work products are publicly evidenced, anchored to the rating bands. It is **not** a statistical measurement and is never presented as one.

## 1.2 Positioning: Diagnostic Capability Assessment, Not an Official Appraisal

Using Week 9's Assessment / Audit / Appraisal taxonomy:

- This is an **internal-improvement-oriented capability assessment** — collaborative, non-punitive, diagnostic — analogous to a **SCAMPI Class C** appraisal or a SPICE diagnostic assessment. Its output is a capability profile and a prioritised improvement plan (Task 2–4), not a scorecard for blame.
- It is **NOT** an official CMMI SCAMPI Class A benchmark maturity rating (which requires a certified Lead Appraiser, a formal appraisal team and 2–3 weeks of artefact triangulation), and **not** a certification audit with NCRs. No result in this report may be quoted as a formal maturity certification of Vialing.

## 1.3 Public-Evidence Protocol and Its Limitations

1. **No internal access.** The group has no access to Vialing's repositories, project boards, effort logs, test reports or staff interviews. Evidence comes exclusively from public artefacts: the official website (`https://www.vialing.com/`, features and privacy pages), the LinkedIn company page and job postings, and third-party people/company directories. All sources are logged with URL and access date in `evidence/public-source-register.csv`.
2. **Vendor claims are not process evidence.** Vialing's website describes customer-domain pain points (data silos, duplicate entry, reconciliation delays, spreadsheets, staff-memory governance) that SkyCMS solves. These are **context** for SkyCMS requirements, not proof that Vialing's own developers lack CM or PPQA. Likewise the outcome figures from Report 1 (40–60% admin turnaround reduction, 25–40% collection improvement, >70% workflow automation, >90% regulation alignment) are **vendor marketing claims, not independently audited internal process metrics**. The ISO/IEC 27001 ISMS statement (S04) is a vendor self-claim; no certificate number or certification-body record was located.
3. **Triangulation rule.** A PA attribute is rated **L** only when at least one direct statement of practice (e.g. the BA & QA job posting's requirements/testing responsibilities) plus a corroborating organisational artefact (dedicated QA/test roles in the IT team) supports it. Marketing adjectives alone support at most **P**; individual self-reported skill tags support at most **P**; missing evidence is reported as **UNASSESSED**, never padded.
4. **Absence of evidence ≠ absence of practice — evidence-capped ratings.** Every rating here is capped by what is publicly observable. A low rating is therefore a statement about **public transparency plus visible practice**, not a proven internal defect. This is stated in the report next to Table 1B so markers can see the conservatism is deliberate.
5. **No F ratings.** No process area has two or more independent public sources describing the same engineering practice in detail, so no attribute reaches F (86–100%). Consequently no PA can pass the step-up gate to Level 2 in this assessment — which is itself the headline finding: Vialing's public footprint evidences role-level execution but not managed process.
6. **Search scope and exclusions.** Searched: official website (features, privacy), LinkedIn company page, LinkedIn Jobs, JobStreet/Hiredly/Glassdoor/Indeed, and people directories. No public source describes Agile/Scrum cadence, branching strategy, CI/CD pipelines, automated test frameworks, code review, or internal process assets. The careers page returns 404 and only one engineering-adjacent posting was retrievable (S03, now closed). **Name-collision exclusion:** the open-source `SkyCMS` projects on GitHub (CWALabs / MoonriseSoftwareCalifornia, .NET-based) are a different product and were excluded from all evidence.

## 1.4 Evidence Confidence Labels

| Label | Definition | PAs in this assessment |
|---|---|---|
| **High** | 2+ independent public sources directly describe the engineering practice (e.g. official technical documentation + a specific job posting). | None (0 PAs) |
| **Medium** | 1 specific public source directly describes the practice, or multiple indirect statements align. | REQM, PPQA, VER, VAL (4 PAs) |
| **Low** | General marketing, company overview, third-party directory or individual self-reported skill tags only. Cap rating at P and flag the gap as evidence-limited. | PP, PMC, CM, MA, OPD, OT (6 PAs) |

The absence of High-confidence PAs is a finding in itself and drives the first recommendation of the gap analysis: establish verifiable internal evidence (process assets, measurement records, audit trails) so future assessments are not evidence-capped.

## 1.5 Threats to Validity and Mitigation

| Threat | Effect | Mitigation |
|---|---|---|
| Single-source evidence for REQM/PPQA/VER/VAL (S03 is one closed job posting) | Ratings could reflect one role's scope, not the whole engineering process | Confidence capped at MEDIUM; corroborated with role structure (S06, S07); gap analysis marks each rating "evidence-limited". |
| Third-party directory data (S06, S07) aggregated from individual profiles | Team size (~10 IT staff) and skill tags are self-reported, not company statements | Used only to support P-level ratings (LOW confidence); never cited as process evidence. |
| Vendor self-claims (S04 ISO 27001; S01 outcomes) | Could overstate capability if taken at face value | Explicitly labelled self-claim; capped at P; certificate verification listed as follow-up. |
| Source age (S03 closed ~4 months before access; S02/S04 undated) | Practices may have changed | Access date recorded for every source; no claim made about current headcount. |
| Assessor bias (group is graded on the assessment) | Temptation to inflate ratings for a "better-looking" profile | Blank = UNASSESSED rule enforced by the script; no F ratings; script output committed unedited. |
