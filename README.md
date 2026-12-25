# CKS222 Group Project — Vialing Software Process Assessment & Improvement (SPI)

Course: **CKS222 Software Process and Life Cycle** (USM, Semester I, 2026/2027)  
Target Company (mandatory continuity from Assignment 1): **Vialing (SkyCMS)**, Cyberjaya, Malaysia  
Deliverables: Single PDF report (**max 30 pages**, video link on cover) + Group video (**max 9 minutes**, all 5 on camera with webcam inset) + individual confidential peer review.

## Team Roster (Gate 1 requires commits from all 5 using USM student emails)

| Member | Matric No. | USM Student Email (`git config user.email`) | Primary Assignment-2 Ownership |
|---|---|---|---|
| Lim Chin Jiek (Leader, Repo Admin) | 24304094 | `jieklc@student.usm.my` | Task 1: Process Assessment (SPICE N-P-L-F) + Report Integration & Submission |
| Gabriel Gan Heng Qing | 24304331 | `gabzerhq@student.usm.my` | Task 2: SPI Part 1 — IDEAL, PDCA & ReMo Correlation |
| Chiew Yee Fan | 25100545 | `chiewyeefan@student.usm.my` | Task 3: SPI Part 2 — 4-View IP Refinement & Implementation Roadmap |
| Aly Irwanshah Bin Azman | 24304970 | `irwanchiew@student.usm.my` | Task 4a: GQM (2-4-6) & Agile EVM (PV, EV, AC, SV, charts) + Data/Scripts |
| Muhammad Yusri Bin Epiyusra | 24304694 | `myusri06@student.usm.my` | Task 4b: Matric-Numbered Sizing Algorithm + Evidence Pack, Tooling Audit & Math Verification |

## Folder Map

```text
CKS222-GroupProject-Vialing/
├── README.md                         # Project overview, git rules and quick-start commands
├── WORK_DIVISION.md                  # Task-by-task ownership, RACI, page budget and schedule
├── GIT_SETUP_AND_GATE1.md            # Per-member git config and unedited commit-log evidence commands
├── task1-assessment/                 # Lim: methodology, capability profile, gap analysis
├── task2-spi-ideal-remo/             # Gabriel: IDEAL, PDCA, ReMo correlation matrix, dependencies
├── task3-ip-refinement/              # Chiew (IPs/roadmap) + Yusri (03-tooling-audit.md)
├── task4-measurement/                # Irwanshah (GQM & EVM) + Yusri (matric sizing & math audit)
├── data/                             # CSV/JSON inputs (SPICE scores, EVM sprint data, velocity, matrics)
├── scripts/                          # Standard-library Python scripts (EVM, SPICE, matric sizing)
├── outputs/                          # Auto-generated tables, summaries and SVG charts for report
├── evidence/                         # Public source register, unedited Gate 1 logs, screenshots
└── report-assembly/                  # 28-page report budget, video script timing & final checklists
```

## Running the Scripts (no pip install required — Python 3 standard library only)

Run from the repository root:

```bash
python scripts/evm_calc.py                  # PV, EV, AC, SV, CV, SPI, CPI, EAC + Burn-Up & Burn-Down SVGs
python scripts/spice_check.py --demo        # Demo run to test N-P-L-F step-up logic (DO NOT submit demo values)
python scripts/spice_check.py               # Real run once achievement_pct values are filled in data/spice_pa_scores.csv
python scripts/matric_sizing.py             # Group matric-seed defect threshold & velocity baseline
python scripts/matric_sizing.py --matric 24304094   # Optional: compute for one individual matric too
```

Generated files land in `outputs/` (`.svg` charts can be inserted into Word/LibreOffice or converted to PNG). Commit updated `outputs/` and `data/` on your own feature branch via Pull Request.

## Golden Rules (Read Before Committing)
1. Configure your USM email **inside this cloned repo** before your first commit — see `GIT_SETUP_AND_GATE1.md`.
2. Never upload via GitHub's browser "Add files" button (it creates commits under personal/noreply emails).
3. Branch (`task1/lim-capability`, etc.), open a PR, get at least **one non-author review**, then merge to `main`.
4. Public sources only for Vialing. Cite URL + access date in `evidence/public-source-register.csv`; never invent internal process facts or fake F ratings.
5. Keep the final PDF **≤ 28 pages (hard cap 30)** including appendices, and target the **31 December 2026** internal submission deadline to stay safe under either 1 Jan or 6 Jan printed due dates.
