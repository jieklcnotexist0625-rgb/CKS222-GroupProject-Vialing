# Work Division, RACI and Internal Milestones

Full formatted explanation is in `CKS222_Group_Project_Work_Division_Plan.docx`. This file is the repo-side operational summary.

## 1. Primary Ownership Matrix (plus cross-review so peer-review scores stay balanced)

| Deliverable | Accountable (A) — 1 only | Responsible (R) support | Consulted (C) | Informed (I) |
|---|---|---|---|---|
| Evidence register & source archive | Muhammad Yusri | Lim Chin Jiek | Gabriel, Chiew | Irwanshah |
| Task 1 SPICE capability profile & gap analysis | Lim Chin Jiek | Muhammad Yusri (evidence) | Gabriel, Chiew | Irwanshah |
| Task 2 IDEAL, PDCA & ReMo correlation | Gabriel Gan Heng Qing | Lim Chin Jiek (gap traceability) | Chiew, Irwanshah | Yusri |
| Task 3 Four-view IP refinement & roadmap | Chiew Yee Fan | Yusri (tooling audit table) | Gabriel, Lim | Irwanshah |
| Task 4a GQM matrix, GQM tree & Agile EVM | Aly Irwanshah | Yusri (math verification) | Chiew (IP KPI link), Gabriel | Lim |
| Task 4b Matric-numbered sizing algorithm | Muhammad Yusri | Irwanshah (script integration) | Lim | Gabriel, Chiew |
| Git Gate 1 evidence pack | Muhammad Yusri | All 5 (own commits) | Lim (repo admin) | — |
| Video deck, recording & unrestricted link | Lim Chin Jiek | All 5 (own slides & segment) | Yusri (timing & upload check) | — |
| Final PDF integration & submission (≤30 pp) | Lim Chin Jiek | Yusri (format/cross-refs QA) | All 5 | — |

RACI note: Yusri is NOT just a formatter. He is Accountable for Task 4b (matric algorithm + independent math audit script work) and the evidence/tooling artefacts, giving him clear technical ownership for the peer review and his video segment.

## 2. Shared Traceability Spine (agree on 26 Dec, then work in parallel)

| Gap ID | Candidate Assessment Gap (verify against public sources) | Primary IP(s) | Measured by (GQM M#) |
|---|---|---|---|
| G1 | Requirements baseline & cross-institution rule traceability (REQM) | IP1 (secondary IP6) | Q1 -> M1, M2 |
| G2 | Configuration/version & release control automation (CM) | IP2 (secondary IP3) | Q1 -> M2; Q2 -> M3 |
| G3 | Late/manual verification & regression bottleneck (VER, VAL) | IP3 (secondary IP2) | Q2 -> M3, M4 |
| G4 | Independent QA & manual audit-trail evidence assembly (PPQA) | IP4 (secondary IP5) | Q3 -> M4, M5 |
| G5 | Weak quantitative progress & process measurement (MA, PMC) | IP5 (secondary IP6) | Q3 -> M5; Q4 -> M6 |
| G6 | Non-standardized process assets & role training/knowledge silos (OPD, OT) | IP6 (cross-cutting support to IP1–IP5) | Q4 -> M6 |

Exact GQM 2-4-6 structure required by brief: **2 Organizational Goals (OG1, OG2)**, **4 Process Questions (Q1–Q4)**, **6 Quantitative Metrics (M1–M6)**.

## 3. Report Page Budget (target 28 pages; hard cap 30 including appendices)

| Report Part | Owner | Pages |
|---|---|---:|
| Cover page (team table + unrestricted video link) | Lim (all verify emails) | 1.0 |
| Table of Contents + short Executive Summary | Yusri / Lim | 1.0 |
| Section 1 Introduction, Vialing continuity, Public-Source Methodology & Limitations | Lim + Yusri | 2.0 |
| Section 2 Task 1 Process Assessment | Lim | 5.0 |
| Section 3 Task 2 SPI Part 1 (IDEAL / PDCA / ReMo) | Gabriel | 5.0 |
| Section 4 Task 3 SPI Part 2 (4 Views + Roadmap + Tooling) | Chiew (+ Yusri tooling table) | 5.0 |
| Section 5 Task 4 Measurement (GQM 2-4-6, Agile EVM, Matric algorithm) | Irwanshah (5.4a) + Yusri (5.5b) | 6.0 |
| Section 6 Conclusion & closed-loop traceability | Lim | 0.5 |
| References | All (Yusri checks APA consistency) | 1.5 |
| Appendix: Gate 1 unedited commit evidence | Yusri | 1.0 |
| **Total** | | **28.0** |

## 4. Schedule (25 Dec 2026 → submit by 31 Dec 2026)

| Date | Milestone & Exit Criteria | Lead |
|---|---|---|
| 25 Dec (night) | Create empty new GitHub repo `CKS222-GroupProject-Vialing`, invite 4 members, set branch protection, everyone runs git config; upload these templates on a `chore/init-template` branch and merge via PR | Lim |
| 26 Dec | 2-hour joint workshop: confirm PA list (10 PAs), freeze G1–G6 & IP1–IP6 wording, start public source collection; split sections into GitHub Issues | All (Yusri records minutes) |
| 27 Dec | Parallel first drafts of Tasks 1–4; fill `public-source-register.csv` with URLs + screenshots; Irwanshah customizes EVM numbers & runs charts; PRs reviewed cross-pair (Lim↔Gabriel, Chiew↔Irwanshah, Yusri checks math) | All |
| 28 Dec | Task 1 N-P-L-F ratings locked from evidence; ReMo correlation matrix locked from G-list; Yusri finalizes matric algorithm run; cross-review of adjacent sections | Lim, Gabriel, Yusri |
| 29 Dec | Content freeze; assemble 12–14 slide deck; 2 timed rehearsals with webcam on (target 8:15–8:40 total) | All (Lim chairs) |
| 30 Dec | Record video once cleanly; upload to OneDrive/Google Drive with "Anyone with link" access; test in incognito; paste link on cover; export Gate 1 git logs; export PDF & verify ≤30 pages | Lim + Yusri |
| 31 Dec | Final group check & submit PDF + video link **before 1 Jan 2027 5:00 PM** (safe under both printed deadlines) | Lim (all confirm) |
