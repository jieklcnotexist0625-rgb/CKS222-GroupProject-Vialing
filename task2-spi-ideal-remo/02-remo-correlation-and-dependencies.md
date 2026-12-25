# ReMo Correlation Analysis & Cross-Functional Dependencies (Gabriel)

Background: Week 10 slide 2 names **Choi et al.'s ReMo (Recommendation Development) Model** for systematic recommendation engineering. Section 3 of the brief specifies what ReMo must do here: correlation analysis on assessment findings, finding inputs/outputs, cross-functional dependencies across Design, Testing, QA, Project Planning, and downstream refinement across 4 views.

Because Week 10 Part 2 slides are not available to the team, **state your exact correlation scoring convention explicitly in the report** (a clearly defined model is rigorous; an unexplained matrix looks generic).

## 3.3.1 Finding Inputs and Recommendation Outputs (ReMo Problem-to-Solution Mapping)
| Finding ID (from Task 1) | Source Process Areas (Functional Domain: Design / Testing / QA / Project Planning) | Finding Input (Assessment finding, rating & evidence) | Root Cause / Constraint Context | Recommendation Output (Recommended practice change) | Candidate IP |
|---|---|---|---|---|---|
| RF1 (G1) | Design, Project Planning | [REQM level & evidence quote] | Multi-campus regulatory rule variability | Requirement baselining, INVEST + GWT criteria, traceability matrix (reuse Report 1 SPEM/GWT) | IP1 |
| RF2 (G2) | Design, Testing, Project Planning | [CM level & evidence] | Manual branching/version drift | Branching policy, versioned baselines, automated CI build & release tags | IP2 |
| RF3 (G3) | Testing, Design | [VER/VAL level & evidence] | End-loaded integration & regression | Test-first (TDD/BDD), V-Model verification gates, automated regression on every PR | IP3 |
| RF4 (G4) | Quality Assurance | [PPQA level & evidence] | Author self-approval, manual audit evidence | Independent PPQA reviews + automated immutable audit logs (reuse Report 1 WP1–WP3 access modes!) | IP4 |
| RF5 (G5) | Project Planning, QA, Testing | [MA/PMC level & evidence] | Intuition-based progress tracking | GQM measurement plan, Agile EVM status reporting, sprint variance corrective action | IP5 |
| RF6 (G6) | Design, Testing, QA, Project Planning | [OPD/OT level & evidence] | Tacit knowledge & memory-based governance | SPEM 2.0 EPG, RACI governance, role-based training & Experience Factory asset reuse | IP6 |

## 3.3.2 ReMo Correlation Matrix (Findings × Improvement Packages)
Define scale clearly in report, e.g. QFD-style relationship strengths: **Strong = 9** (directly resolves root cause), **Medium = 3** (partially addresses root cause or removes a major dependency blocker), **Weak = 1** (enabling/supporting or indirect benefit), **Blank/0 = no direct correlation**. State why the matrix has non-zero off-diagonal relationships (IPs overlap and reinforce each other — a real SPI portfolio, not 6 isolated silos).

| Finding \ IP | IP1 Req. Traceability | IP2 CI/CD & Config | IP3 Shift-Left V&V | IP4 PPQA & Audit | IP5 GQM/EVM Measure | IP6 SPEM EPG & Training | Row Weight Sum (Priority Score) | Normalized Priority % |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| RF1 (G1) | 9 | 1 | 3 | 1 | 1 | 3 | [sum] | [%] |
| RF2 (G2) | 1 | 9 | 3 | 1 | 3 | 1 | | |
| RF3 (G3) | 3 | 3 | 9 | 3 | 3 | 1 | | |
| RF4 (G4) | 1 | 3 | 3 | 9 | 3 | 3 | | |
| RF5 (G5) | 1 | 1 | 3 | 3 | 9 | 3 | | |
| RF6 (G6) | 3 | 3 | 3 | 3 | 3 | 9 | | |
| **Column Total (IP Demand)** | [sum] | | | | | | **[Grand Total = sum of row sums = sum of col sums]** | 100% |
| **IP Priority Rank (by column total)** | [rank] | | | | | | | |

Check: row sums and column sums must add to the same grand total (show the check!). Then explain how IP priority feeds Task 3 sequencing (e.g., IP6 SPEM EPG and IP1/IP2 foundation early, etc. — or pilot-cost-adjusted priority: Priority Score ÷ relative cost weight from Task 3 Business Value view, so sequencing isn't based on correlation alone). Adding a cost/benefit priority cross-check impresses examiners.

## 3.3.3 Cross-Functional Inputs, Outputs and Dependencies (Brief requirement: Design, Testing, QA, Project Planning)
| Functional Area | Inputs Received From Others (needed before work starts) | Outputs Delivered To Others | Cross-Functional Dependency / Handoff Risk | Process Control to Manage Dependency (from IPs) |
|---|---|---|---|---|
| **Design** (architecture, module detailed design, rules) | Project Planning: prioritized backlog, release scope, regulatory rules; QA: non-functional & audit requirements | Approved design specs, interface definitions, requirement-to-design trace links to Testing | Late requirement changes from Planning; design decisions held in memory (G6); Testing receives specs too late to write early test cases (G3) | IP1 RTM + GWT acceptance criteria at sprint planning; IP6 EPG design templates; joint Design-Testing review gate |
| **Testing** (unit, integration, system, UAT execution) | Design: testable specs & acceptance criteria; Project Planning: release schedule; QA: quality gate policy | Defect reports, test coverage & pass-rate results, regression evidence to QA/Planning | Receiving unstable builds from Design (G2); late handoff causes defect backlog compression (Week 12 CFD diverging bands) | IP2 automated CI build artifact every commit; IP3 test-first & shift-left parallel test specification (Report 1 V-model!) |
| **Quality Assurance** (process audit, PPQA reviews, quality gates) | Testing: test results & defect logs; Design: review checklists & baselines; Planning: milestone dates | Audit findings/NCRs, CI gate release decision records, process compliance ratings to Planning & sponsor | If QA only checks at the end, it cannot prevent defects; author self-approval undermines independence (Report 1 lesson) | IP4 independent Reviewer/Gatekeeper roles (read-only CI report), scheduled PPQA checklists per sprint |
| **Project Planning** (estimation, scheduling, resource allocation, monitoring) | Testing & QA: velocity, defect trends, rework effort; Design: size estimates; QA: audit status | Prioritized backlog, sprint/release baselines (PV), resource commitments, corrective action directives | Unrealistic commitments ignoring velocity & defect rework (Brooks's Law risk from Week 12 case study); stakeholders override scope without baseline change control | IP5 Agile EVM dashboard (SV/SPI/CV/CPI) & capacity-based sprint commitment using matric-verified velocity baseline |
