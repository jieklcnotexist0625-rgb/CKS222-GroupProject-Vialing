# SPI Implementation Roadmap, Risk Mitigation and Change Governance (Chiew)

## 4.2 Implementation Roadmap (Phased 12-Month Plan + Pilot Focus)
Include a clean visual timeline/Gantt figure (draw in draw.io/Excel or table shading) plus this table:

| Roadmap Stage | Timeframe | IPs Deployed | Milestones & Exit Gates | Resource Allocation | Expected SPICE Capability Movement |
|---|---|---|---|---|---|
| Stage 1 — Foundation & Governance | Month 1–3 | IP6 (SPEM EPG v1, RACI, training kickoff) + IP1 design (RTM standard) | M1: SPI Charter & CCB signed; M2: EPG published & 100% pilot team trained; Gate G0→G1: PA 3.1 definitions documented | 1 part-time Process Owner, EPG team (20% allocation) | OPD/OT PA 3.1 moves from N/P toward P/L |
| Stage 2 — Pilot Implementation on One SkyCMS Release | Month 3–6 (Sprints 1–8 — ties to Task 4 Agile EVM!) | IP1 + IP2 + IP3 pilot on Admissions & Fee Reconciliation release; IP5 EVM dashboard baseline active | M3: CI pipeline live & blocking red builds; M4: Sprint S4 mid-pilot EVM review (SV/SPI corrective action); M5: UAT gate with DRE & threshold check | 2 cross-functional Scrum teams, 1 DevOps Engineer (50%), 1 V&V lead | REQM, CM, VER/VAL PA 1.1 → L/F; PA 2.1/2.2 → P/L |
| Stage 3 — Evaluation, Packaging & Scale-Out | Month 6–9 | IP4 (PPQA audits full cadence) + IP5 full dashboard across SkyCMS teams; refine IPs using pilot feedback | M6: pilot retrospective & QIP Analyze complete; M7: Experience Base packages approved; Gate: pilot metrics meet GQM decision criteria | Experience Factory / QA leads + Product Owners | CM, VER, MA, PPQA target Level 2 (PA 1.1 & 2.x strong) |
| Stage 4 — Institutionalization & Continuous Improvement | Month 9–12 | Scale all refined IP packages to remaining SkyCMS modules; quarterly PDCA audits | M8: organization-wide process audit & SPICE re-assessment vs baseline; M9: quarterly improvement council review | CTO sponsor + Process Council (ongoing 10% governance time) | Sustained Level 2 across project PAs; Level 3 progression on OPD/OT |

## 4.3 Risk Mitigation Table (Brief requirement)
Calculate `Risk Exposure = Likelihood (1–5) × Impact (1–5)` and sort highest first. Include concrete owners.

| Risk ID | Implementation Risk | L (1–5) | I (1–5) | Exposure | Mitigation Strategy (preventive) | Contingency / Fallback | Owner |
|---|---|---:|---:|---:|---|---|---|
| R1 | Team perceives CI/PPQA gates as bureaucratic overhead slowing delivery | 4 | 4 | 16 | Start with lightweight automated CI checks (5–8 min runtime) and co-design DoD with developers; publicize short-term wins (Kotter Step 6) | Temporarily pilot warnings-only mode for 1 sprint (never disable security/payment gates), fix slow jobs | Chiew / QA Lead |
| R2 | Multi-campus legacy customizations make requirement traceability (IP1) costly to retrofit | 4 | 4 | 16 | Apply RTM prospectively to new release scope only (pilot admissions/billing increment), do not rewrite all legacy backlog | Limit baseline scope to release-critical regulatory & payment user stories | Product Owner |
| R3 | Agile EVM metrics (EV, velocity) misused to pressure individuals rather than improve process (Goodhart's Law / Cobra effect, Week 12 slide 34) | 3 | 5 | 15 | State explicitly metrics measure **process/system health**, never individual ranking; use aggregate team SP & completed-work EV; data transparency | Escalate to steering committee; reset dashboard to team-level trends if gaming signals appear | PMO / Yusri |
| R4 | Tooling / subscription costs exceed budget (CI minutes, test cloud, dashboard licenses) | 3 | 3 | 9 | Use open-source/self-hosted runners & existing Git/Jira stack first; cost cap defined in Business Value view | Defer optional paid plugins; prioritize highest-correlation IPs first (Task 2 priority matrix) | PMO |
| R5 | Key personnel turnover loses process knowledge (tacit knowledge risk, Week 11) | 3 | 4 | 12 | Pair programming (Report 1 XP), documented EPG checklists, cross-training of backup gatekeepers, packaged assets in Experience Base | Rotate gatekeeper assignments each sprint; keep EPG shareable & searchable | Process Owner |
| R6 | Schedule slippage during SPI rollout itself | 3 | 4 | 12 | Track SPI pilot with Task 4 Agile EVM; if CPI/SPI < 0.90 for 2 consecutive sprints trigger corrective action (re-scope non-critical IP tasks) | Reduce scope of Stage 2 pilot increment rather than adding late developers blindly (Week 12 Brooks's Law simulation lesson!) | Lim / Chiew |

## 4.4 Resistance Management — Kotter's 8-Step Change Model (Week 11 slide 21)
Apply all 8 steps explicitly (not just namedropping):

| Kotter Step | Concrete Action at Vialing | Resistance Barrier Addressed |
|---|---|---|
| 1. Create a sense of urgency | Show Task 1 capability gaps and cost-of-poor-quality multiplier (Week 12 CoQ production-escape cost vs early prevention); link to SkyCMS multi-institution compliance risk | Complacency ("current releases are good enough") |
| 2. Build a guiding coalition | Form cross-functional SPI steering group: CTO sponsor, QA lead, DevOps engineer, Product Owner, respected senior developers (not management-only) | Top-down mandate distrust |
| 3. Form a strategic vision & initiatives | Simple vision: "Every SkyCMS release is traceable, continuously integrated, and evidence-gated — no spreadsheet firefighting"; 6 clear IPs from ReMo | Confusion about "yet another process" |
| 4. Enlist a volunteer army | Recruit early-adopter pilot team members for Stage 2; allow developers to co-design CI rules and EPG templates | Passive compliance vs active ownership |
| 5. Remove barriers | Provide dedicated EPG/tooling training hours (IP6); remove conflicting KPI pressure that rewards feature count over quality | Skill gaps, time poverty, perverse incentives (Goodhart) |
| 6. Generate short-term wins | Publicize measurable wins by Sprint 3–4 of pilot: build failure caught pre-merge, reduction in reconciliation/release defects, CI feedback < 10 min | Cynicism from previous failed SPI attempts |
| 7. Sustain acceleration | Expand wins to next module pairs only after PDCA review; avoid declaring victory after one pilot | Early complacency / scope creep |
| 8. Institute change (anchor in culture) | Embed EPG adherence in onboarding, promotion/competency expectations and quarterly SPICE self-assessments; celebrate teams using blameless lessons-learned | Reversion to old informal habits once pressure drops |

Note culture principle from Week 11 slide 21: **"Culture Over Process — build a blameless learning culture."**

## 4.5 Process Change Governance (who approves changes to the process itself)
- **Change Control Board (CCB) / Process Council**: chaired by Process Owner (CTO delegate), members from QA (PPQA independence), Project Planning (PMO), V&V/Testing, and developer representative. Meets monthly and after pilot Stage 2.
- **Process Change Lifecycle**: proposal linked to GQM deviation or gap ID → impact assessment across SPEM roles/work products (Münch tailoring logic from Report 1) → pilot on one team → review against GQM decision criterion → versioned merge into SPEM EPG with changelog → broadcast via training.
- **Experience Factory & QIP loop (Week 11 slides 9–15)**: separate Project Organization (delivers SkyCMS releases) from Experience Organization (maintains process models, baselines & experience packages). After each QIP cycle, Analyze results and Package reusable assets into the 4 Experience Base classes from Week 11 slide 14: Data Assets (defect/effort logs, EVM history), Resource Models (productivity/velocity baselines), Process Models (updated tailored SPEM EPG schemas), Product Models (reusable GWT test templates, test suites & checklists).
- **GSD / Fuzzy-AHP optional mention (Week 11 slides 22–23)**: only include briefly if you mention distributed campus-client stakeholders — keep concise so you do not exceed page budget.
