# Task 1 Methodology and Evidence Boundaries (Drafting Template)

## 1.1 Framework Chosen: ISO/IEC 15504 (SPICE) / ISO/IEC 33000 Process Capability Model
- Dimension 1 (Process Dimension): selected Process Reference Processes mapped to CMMI-DEV v1.3 PAs for traceability: REQM, PP, PMC, CM, PPQA, MA, VER, VAL, OPD, OT. Justify selection in 1 paragraph: these 10 PAs cover project planning/execution, requirements, configuration, QA, measurement, V&V and organizational standardization — the areas where campus-SaaS delivery failures concentrate.
- Dimension 2 (Capability Dimension): capability levels 0–5 exist, but assess against **Levels 0–3** in detail (Incomplete=0, Performed=1, Managed=2, Established/Defined=3) using process attributes **PA 1.1, PA 2.1, PA 2.2, PA 3.1** (and mention PA 3.2 only if evidence exists; if PA 3.2 is required for Level 3 by lecturer, add rows to CSV and state rule). [DECISION TO CONFIRM AT 26 DEC WORKSHOP: include PA 3.2 for all 10 PAs or assess Levels 0–2 as primary target with Level 3 as stretch target. Recommended: assess attributes PA 1.1, 2.1, 2.2 as core and PA 3.1/3.2 for Level-3 target gaps.]
- N–P–L–F rating scale (Week 9): N = Not Achieved (0–15%), P = Partially Achieved (16–50%), L = Largely Achieved (51–85%), F = Fully Achieved (86–100%).
- Step-up rule (Week 9 non-negotiable rule): to reach Capability Level N, all process attributes at levels below N must be rated **F** and Level N attributes must be rated at least **L**. PA 1.1 must be L or F for Level 1. State this rule verbatim in report so Level 0/Partial ratings are transparently derived.

## 1.2 Positioning: Diagnostic Capability Assessment, Not an Official Appraisal
Use Week 9's Assessment vs. Audit vs. Appraisal taxonomy:
- This is an **internal-improvement-oriented capability assessment** (analogous to a **SCAMPI Class C** / SPICE diagnostic assessment), collaborative and non-punitive, producing a Capability Profile and prioritized improvement plan.
- Explicitly state it is **NOT** an official CMMI SCAMPI Class A benchmark maturity rating (which requires a certified Lead Appraiser, formal appraisal team and 2–3 weeks of artifact triangulation) and **not** a certification audit with NCRs.

## 1.3 Public-Evidence Protocol and Its Limitations (write honestly)
1. No internal access: group has no access to Vialing's internal repositories, project boards, payroll/effort logs or interviews. Therefore evidence comes exclusively from public artifacts: official website (`https://www.vialing.com/`), LinkedIn company profile (`https://www.linkedin.com/company/vialing`), public engineering/QA job advertisements (JobStreet, LinkedIn Jobs, Hiredly, MyCareersFuture), technical documentation/API docs, case studies, security/PDPA statements, press releases and release notes.
2. Distinguish vendor product claims from vendor engineering process evidence:
   - Vialing's website describes problems faced by higher-education institutions (data silos, duplicate entry, fee/eligibility reconciliation delays, spreadsheets, reliance on staff memory) that SkyCMS is marketed to solve. These illustrate **customer-domain operational complexity** that SkyCMS must manage — they are **context**, not direct proof that Vialing's own developers lack CM or PPQA.
   - Vendor-published outcome figures from Report 1 (40–60% admin turnaround reduction, 25–40% student receivable collection improvement, >70% workflow automation, >90% regulation alignment) are **vendor marketing claims, not independently audited internal process metrics**.
3. Triangulation rule: a PA attribute is rated **L** only when at least one direct statement of practice (e.g., job requirement for CI/CD, Git branching, automated testing, code review, Jira/Scrum) plus a corroborating artifact supports it. Marketing adjectives alone support at most **P** or remain **UNASSESSED**; missing evidence is reported honestly as unassessed, never padded.
4. Suggested public search keywords for team: `"Vialing" software engineer`, `"Vialing" developer JobStreet`, `"Vialing" QA engineer`, `"Vialing" Scrum OR Agile OR CI/CD`, `"SkyCMS" case study`, `"Vialing" PDPA security`.

## 1.4 Evidence Confidence Labels
Define and use consistently in the profile table:
- **High**: 2+ independent public sources directly describe the engineering practice (e.g., official technical doc + specific job posting).
- **Medium**: 1 specific public source directly describes the practice, or multiple indirect statements align.
- **Low**: general marketing or company overview only (cap rating at P and flag gap as evidence-limited).
