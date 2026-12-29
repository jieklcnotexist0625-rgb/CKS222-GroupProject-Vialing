# SPI Implementation Roadmap, Risk Mitigation, Governance & Tooling (Sections 4.2–4.6)

> **Target Organization:** Vialing Sdn Bhd (SkyCMS). Roadmap milestones use **`MS1–MS9`** (distinct from GQM metrics **`M1–M6`**). Staffing and budget figures are **modeled planning assumptions** grounded in public sources (70+ campuses S02; hybrid BA/QA S03; unverified ISO 27001 self-claim S04; PDPA 2010 S05; ~10 IT staff est. S06 LOW; MQA S08; S01 cited for domain context only).

---

## 4.2 Phased 12-Month Implementation Roadmap

`IP1–IP6` deploy across four **IDEAL/PDCA** stages. **Stage 2 (Months 3–6, Sprints S1–S8)** pilots `IP1–IP3` (plus sprint-gate `IP4` and `IP5`) on **SkyCMS Admissions & Fee Reconciliation**, linked to Task 4 Agile EVM (`data/evm_sprints.csv`, `BAC = RM 120,000`, `PV = RM 15,000/sprint`).

![Figure 4.1: Vialing SkyCMS 12-Month SPI Implementation Roadmap](roadmap-gantt.png)

*Figure 4.1: 12-month roadmap (`roadmap-gantt.png`; vector: [`roadmap-gantt.svg`](roadmap-gantt.svg)), highlighting Stage 2 Pilot (M3–M6 / S1–S8, `BAC = RM 120,000`) and exit gates `MS1–MS9`.*

| Stage (IDEAL) | Timeframe | IPs Deployed | Milestones & Exit Gates (`MS1–MS9`) | Modeled Resources | SPICE Movement (vs Task 1) |
|---|---|---|---|---|---|
| **Stage 1 — Foundation** *(Establishing)* | **Months 1–3** *(M1–M2 + M3 S1)* | **IP6** (SPEM 2.0 Notion EPG v1, 1-A RACI, training); **IP1** RTM; **IP2/IP3** CI setup | **MS1** (M1): Charter & CCB signed.<br>**MS2** (M2): EPG v1 & 100% pilot trained.<br>**Stage 1 Gate**: PA 3.1 process & backlog approved. | Process Owner (20%); EPG group (20%); ~4 hrs/role training (~10 IT staff est., S06 LOW) | `OPD` (PA 1.1/3.1=P) & `OT` (UNASSESSED) → PA 1.1=L, 3.1=P/L |
| **Stage 2 — Pilot Release** *(Acting — EVM)* | **Months 3–6** (**Sprints S1–S8**, `BAC RM 120k`) | **IP1–IP3** on **Admissions & Fee Reconciliation**; sprint-gate **IP4**; **IP5** EVM | **MS3** (Mid M3/S1): CI blocking red builds (WP3).<br>**MS4** (M4/**S4 EVM**): PDCA at `SV = −RM 6,000` (`SPI = 0.90`, `CV = −RM 5,000`, `CPI ≈ 0.92`).<br>**MS5** (M6/**S8 Exit**): UAT pass (`SV = RM 0`, `SPI = 1.00`, `AC = RM 117,000`, `CV = +RM 3,000`, `CPI ≈ 1.03`), `M1 ≥ 95%`, `M4 DRE ≥ 92%`, ≤ `0.99/KLOC`. | 2 Scrum teams (splitting BA/QA S03 into non-author Reviewer/Gatekeeper); DevOps (50%); V&V (50%); PMO (25%) | `REQM` (L1→L2), `CM` (0/P 40%→L2), `VER` (L1→L2), `VAL` (0/P→L2): PA 1.1→**F**, 2.1/2.2→**L** |
| **Stage 3 — Evaluate & Package** *(Learning)* | **Months 6–9** *(M7–M9)* | **IP4** (full PPQA/NCRs) + **IP5** (full GQM/EVM); refine **IP1–IP3**, **IP6** | **MS6** (M7): Blameless retro & QIP *Analyze*.<br>**MS7** (M9): Experience Base (4 classes) approved & GQM scale gate (`M1–M6`). | Experience Factory/QA (30%); POs (20%); PMO (30%); peer reviewers | `PPQA` (L1→L2), `MA` (0/N 15%→L2), `PMC` (0/P→L2): PA 1.1→**F**, 2.1/2.2→**L** |
| **Stage 4 — Institutionalize** *(Leveraging)* | **Months 9–12** *(M10–M12)* | Scale **IP1–IP6** to remaining modules (exams, records, PDPA/MQA); quarterly PDCA | **MS8** (M11): Org PPQA audit & SPICE re-assessment (`M6 ≥ 85%`).<br>**MS9** (M12): Council review & Year-2 QIP charter. | CTO Sponsor + Process Council (10%); self-sustaining Scrum teams | **Sustained L2** across project PAs (`REQM`–`PMC`); **L3 stretch** `OPD`/`OT` |

---

## 4.3 Implementation Risk Mitigation Table

`Exposure = Likelihood (1–5) × Impact (1–5)`, strictly sorted descending.

| ID | Implementation Risk | L | I | Exp | Preventive Mitigation | Contingency / Fallback | Owner |
|---|---|---:|---:|---:|---|---|---|
| **R1** | CI/PPQA gates (`IP2`, `IP4`) seen as bureaucratic drag | 4 | 4 | **16** | Cap PR CI ≤ 8 min; co-design DoD; share S3–S4 wins (Kotter Step 6) | Warnings-only 1 sprint on non-security lint while tuning jobs (never bypass security/payment gates) | QA Lead / Process Owner |
| **R2** | Legacy customizations across 70+ campuses (S02) inflate RTM (`IP1`) | 4 | 4 | **16** | Apply RTM/GWT **prospectively** to Stage 2 pilot scope; skip legacy retrofit | Limit baseline to release-critical MQA/PDPA & financial stories | Product Owner |
| **R3** | EVM/GQM metrics pressure individuals (**Goodhart's Law / Cobra Effect**, Week 12 Slide 35) | 3 | 5 | **15** | Enforce Week 12 Slide 35: **"Measure Process, Not People"** & **"Data Transparency"**; team trends only; pair DRE with escaped defects | Escalate gaming to CCB; remove individual views & reset to flow trends | PMO / Measurement Lead |
| **R5** | Turnover erodes tacit knowledge (~10 IT staff est. S06 LOW; S03; Week 11 Slide 24) | 3 | 4 | **12** | XP pair programming (Report 1), searchable Notion EPG (`IP6`), backup gatekeepers, Experience Base | Rotate Reviewer/Gatekeeper roles every sprint to eliminate silos | Process Owner (EPG Lead) |
| **R6** | Rollout slippage tempts late hiring (**Brooks's Law**, Week 12 Slide 40) | 3 | 4 | **12** | Track via EVM (`M3`); if `SV < 0` (`SPI ≤ 0.90`) for 2 sprints, re-scope & automate tests (Week 12 Slide 40: +5 devs added +1 mo to 2-mo slip; automated regression cut delay to 2 wks) | De-scope non-critical pilot items rather than adding late staff; protect core gates | Delivery Lead / Scrum Master |
| **R4** | Tooling/license costs exceed budget | 3 | 3 | **9** | Use OSS/self-hosted runners, existing Git/issue stack & Python CSV (`scripts/`) first | Defer optional BI/cloud tiers; fund `P1/P2` IPs (`IP3`, `IP4`, `IP1`, `IP2`) first | PMO / CTO Sponsor |

---

## 4.4 Resistance Management — Kotter's 8-Step Change Model

Applies all eight steps (**Week 11 Slide 21**) under: **"Culture Over Process — Build a blameless learning culture."**

| Kotter Step (Week 11 Slide 21) | Concrete Action at Vialing SkyCMS | Barrier Addressed |
|---|---|---|
| **1. Create a sense of urgency** | Link Task 1 gaps (`CM` 40%, `MA` 15%, `VER`/`PPQA` L1) with **Week 12 Slide 25** CoQ multipliers (`1×` Req [$500], `3–6×` Design, `10×` Coding, `15–40×` Testing, `100–200×` Prod Escape [$100,000/bug]) & PDPA/MQA risk | Complacency |
| **2. Build a guiding coalition** | Cross-functional Steering Group: CTO, independent QA Lead, DevOps, PO, senior engineers | Mandate distrust |
| **3. Form a strategic vision & initiatives** | *"Every SkyCMS release is traced, continuously integrated, and evidence-gated"* via `IP1–IP6` | Process confusion |
| **4. Enlist a volunteer army** | Recruit early-adopter devs & hybrid BA/QA (S03) into pilot teams to co-design CI gates, DoD & EPG | Passive compliance |
| **5. Remove barriers** | Protect ~4 hrs/role training (`IP6`), remove volume-only KPIs (Week 12 Slide 35), automate logs (`IP2`, `IP4`) | Skill/time/KPI friction |
| **6. Generate short-term wins** | Share **Sprints S3–S4** wins: PRs gated `< 10 min`, immutable WP3 trails, S4→S8 EVM recovery (`SPI 0.90→1.00`, `CV +RM 3k`) | Cynicism |
| **7. Sustain acceleration** | Scale `IP1–IP6` only after Stage 3 QIP *Analyze* & CCB gate (`MS7`); fix retro friction | Premature victory |
| **8. Institute change** | Embed EPG in onboarding, micro-QIP retros (Week 11 Slide 23), quarterly SPICE checks (`MS8`), blameless post-mortems (Slide 24) | Habit reversion |

Process Council pairs **Meta-Measurement** (**Process Adoption `M6 ≥ 85%`**, Defect Escape, Cycle Time, Dev Satisfaction, Business Impact — Week 11 Slide 25) with blameless retrospectives to prevent box-ticking.

---

## 4.5 Process Change Governance, QIP & Experience Factory

- **CCB / Process Council:** Chaired by Process Owner (CTO delegate) with Independent QA (non-author PPQA), PMO, V&V, DevOps & rotating Dev Rep under Report 1's **1-A RACI**. Meets monthly plus gates `MS4`, `MS5`, `MS7`, `MS8`, `MS9`.
- **Versioned EPG Lifecycle:** *Proposal* (`M1–M6` breach, retro, or `G1–G6`) → *Impact & Tailoring* across SPEM 2.0 roles (Developer/Author, Reviewer, Static Analysis Gatekeeper) & `WP1–WP3` via **Münch's 4 Ps** (*Project, Product, Process, People*) → *Pilot* → *GQM Check* → *CCB SemVer Merge* in **Notion EPG** → *Training* (`IP6`).
- **Basili's QIP (6 Steps) & Symmetrical Loops (Week 11 Slides 9–13):** **1. Characterize** → **2. Set Goals** (`OG1–OG2`, `M1–M6`) → **3. Choose Process** (`IP1–IP6`) → **4. Execute** (S1–S8 + micro-QIP retros, Slide 23) → **5. Analyze** (`MS6`) → **6. Package** (`MS7`). Dual **symmetrical loops** pair *Project Control* (S4 PDCA recovery) with *Corporate Capitalization* (converting tacit knowledge, Slide 24, into explicit assets).
- **Experience Factory & 4 Asset Classes (Week 11 Slides 12–14):** Separates **Project Organization** (delivery) from **Experience Organization** (Process Owner + QA/PMO packaging) across four Experience Base classes:
  1. **Data Assets:** EVM datasets (`data/evm_sprints.csv`), defect/DRE logs, immutable WP3 reports, PPQA NCRs.
  2. **Resource Models:** Velocity curves, productivity baselines (refining RM 600/day rate), onboarding profiles.
  3. **Process Models:** Versioned SPEM 2.0 Notion EPG schemas, Münch 4 Ps tailoring, 1-A RACI, CCB checklists.
  4. **Product Models:** INVEST/GWT templates, V-Model test packs (Admissions, PTPTN/MARA/FPX Fees, MQA trails), SAST guides.
- **Empirical Grounding (Week 11 Slide 29):** NASA Goddard's SEL validated QIP/GQM/Experience Factory over 15 years (**−75% defect density**, **+35% productivity gain**), grounding Vialing's Year-1 targets.

---

## 4.6 Process Tooling Audit Summary

*Summarizes the full tooling audit in `task3-ip-refinement/03-tooling-audit.md` mapped to Task 1 PAs and `IP1–IP6`. Licensing notes are indicative estimates pending vendor verification.*

| Tool Category | Gap | Recommended Options | PA & IP | Automated Gate / Evidence | Cost / Risk Note |
|---|---|---|---|---|---|
| **VCS & Review** | Unverified Git (`G2`, `G4`) | GitHub Ent. / GitLab / Bitbucket (`CODEOWNERS`, branch rules) | `CM`, `PPQA` (`IP2`, `IP4`) | Non-author review, PR trail; blocks `main` push | Per-seat; reuse existing Git |
| **CI/CD** | No per-commit CI (`G2`, `G3`) | GitHub Actions / GitLab CI / Jenkins | `CM`, `VER` (`IP2`, `IP3`) | PR build/test/lint; **immutable CI Gate Report** (RO, WP3) | Minute caps; quarantine flakes |
| **SAST / SCA** | Unverified quality gates (`G3`, `G4`) | SonarQube / SonarCloud + OWASP Dep-Check / Snyk | `VER`, `PPQA` (`IP3`, `IP4`) | Blocks critical smells, CVEs, **McCabe `V(G) ≤ 10`** (Week 12 Slide 23) | FP triage rules (Report 1) |
| **RTM & Backlog** | Multi-campus trace (`G1`, S02) | Jira + Confluence / Azure Boards + **Notion EPG** | `REQM`, `OPD` (`IP1`, `IP6`) | Traces Story → GWT → PR → Test → Tag (`M1 ≥ 95%`) | Lean 5-state board |
| **Test Automation** | End-loaded tests (`G3`) | Pytest/JUnit/Jest + Postman/Newman + Playwright/Cypress | `VER`, `VAL` (`IP3`) | JUnit XML & coverage; feeds `M4` DRE (`≥ 92%`) & `0.99/KLOC` | Favor unit/API over brittle UI |
| **Audit & NCR** | Manual MQA/PDPA (`G4`) | Jira Audit/NCR types + Confluence templates | `PPQA` (`IP4`) | Logs NCR owner, root cause, due date & closure (`M5 ≥ 90%`) | Authors cannot self-close NCRs |
| **GQM & EVM** | Intuition tracking (`G5`, `MA` 15%) | Python CSV (`scripts/`) → Power BI / Metabase / Grafana | `MA`, `PMC` (`IP5`) | `PV/EV/AC/SV/CV/SPI/CPI`, velocity, Burn-Up/Down & CFD (Week 12) | Start with auditable Python CSV |

**Governance Caveat (Week 11):** Automation lowers evidence cost, **but tooling supports process discipline and never substitutes for governance or culture**. Without CCB oversight, blameless retrospectives, and ethical team-level measurement (Week 12 Slide 35), automated gates merely formalize bureaucratic "box-ticking" or incentivize gaming.
