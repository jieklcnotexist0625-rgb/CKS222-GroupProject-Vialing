# Matric-Numbered Sizing Algorithm: Defect Threshold and Sprint Velocity (Yusri)

## Read This First — Important Transparency Note
The brief requires executing a **Matric-Numbered Sizing Algorithm** to calculate **Defect Threshold** and **Sprint Velocity**. The PDF supplied by the team (`cks222_week12_software_process_measurement_v2 (LECTURE ONLY).pdf`) does **not** contain this formula (it was likely in a tutorial/lab or non-lecture deck). The team has checked and does not currently have additional slides.

Therefore:
- This template implements a **self-defined, explicitly documented matric-parameterized baseline model** built on **Week 12's published metrics and benchmarks** and computes it step-by-step with `scripts/matric_sizing.py`.
- In your report's Task 4, describe the steps clearly and transparently (do NOT fabricate a citation to a non-existent slide number claiming the lecturer gave `alpha`/`beta`). Frame it as: applying matric-numbered baseline parameterization to the Week 12 defect-density and velocity metrics.
- Keep formulas in one small code block so if any member later recalls the lecturer's tutorial formula, you only replace `alpha`/`beta` formulas in the script and rerun — every table in report regenerates automatically.

## Step-by-Step Algorithm (as implemented in `scripts/matric_sizing.py`)

### Step A — Derive the Group Matric Seed `K`
Using the five team matric numbers, take the last two digits of each matric and sum them:
- Lim Chin Jiek (`24304094`) → 94
- Gabriel Gan Heng Qing (`24304331`) → 31
- Chiew Yee Fan (`25100545`) → 45
- Aly Irwanshah Bin Azman (`24304970`) → 70
- Muhammad Yusri Bin Epiyusra (`24304694`) → 94
- `K = 94 + 31 + 45 + 70 + 94 = 334` (also compute each individual matric variant using `python scripts/matric_sizing.py --matric <matric_no>` if you want a cross-check table of all 5 individual results!).

### Step B — Defect Threshold Calculation (Week 12 DD & CoQ linkage)
1. Defect Density definition (Week 12 slide 24): `DD = Total Defects Found / Software Size (KLOC or FP)`.
2. Industrial benchmark anchor (Week 12 slide 24 text: "High-quality industrial code aims for `< 1.0 bug / KLOC` prior to release"): set `DD_base = 1.0 defects/KLOC`.
3. Matric modulation factor (bounded ±5% around benchmark):
   `alpha = 1 + ((K mod 11) − 5) / 100`
   For `K = 334`: `K mod 11 = 4` → `alpha = 1 + (4 − 5)/100 = 0.99`.
4. **Defect Threshold**:
   `DD_threshold = DD_base × alpha = 1.00 × 0.99 = 0.99 defects/KLOC`.
5. Translate density threshold into a release defect-count budget for target size `S` KLOC (config default `S = 12.0 KLOC`):
   `Defect Budget = floor(DD_threshold × S)` = `floor(0.99 × 12.0)` = `floor(11.88)` = **11 defects** maximum allowable defect budget for a 12 KLOC release increment.
   - **Consistency tip for group**: State explicitly in the report which defect count the budget governs — e.g., **residual open defects discovered at or after release** (or pre-release defects per the Week 12 `DD = Total Defects Found / Size` formula — pick one definition and use it consistently in script and text). Also pair the Defect Threshold gate with **DRE ≥ target** (e.g., DRE ≥ 92%): a team should never appear to "pass" a low-defect threshold simply by testing less! That is a sharp, defensible engineering point examiners appreciate.

### Step C — Sprint Velocity Baseline & Adjustment (Week 12 Flow Metrics linkage)
1. Week 12 definition: Velocity = story points (or work items) completed per sprint; Little's Law: `Cycle Time = WIP / Throughput`.
2. Historical average velocity `V_mean` from modeled pilot input (`data/sprint_velocity.csv`, completed SP across 6 sprints: 24, 26, 28, 29, 30, 31 → mean = `168 / 6` = **28.0 SP/sprint**; verify via script output!).
3. Matric capacity modulation factor (bounded ±3%):
   `beta = 1 + ((K mod 7) − 3) / 100`
   For `K = 334`: `K mod 7 = 5` → `beta = 1 + (5 − 3)/100 = 1.02`.
4. **Adjusted Target Sprint Velocity**:
   `V_target = round(V_mean × beta, 1)` = `round(28.0 × 1.02, 1)` = **28.6 SP/sprint**.
5. Report the range of individual matric seeds too (run script for all 5 matrics and summarize min–max velocity targets, showing robustness of team commitment).

## Step D — Interpretation & Link Back to Agile EVM and GQM
Explain in 1–2 paragraphs:
- How `DD_threshold` feeds the release quality gate alongside DRE and PPQA review (links to M4 and IP3/IP4).
- How `V_target` bounds realistic sprint commitment in Project Planning (links to IP5 and Agile EVM `PV` planning — prevents over-allocating story points and then explaining negative `SV` as purely "team laziness").
- Reiterate that sprint inputs are modeled for demonstration, and all intermediate arithmetic is machine-verified by `scripts/matric_sizing.py` (Yusri also checks Irwanshah's EVM script outputs).

## Verification Sign-off (Yusri)
- [ ] Ran script without errors; committed `matric_parameters.json`, `sprint_velocity.csv`, and regenerated `outputs/matric_sizing_results.md`.
- [ ] Checked every sum/modulo/factor by hand against script output.
- [ ] Report table numbers match `outputs/matric_sizing_results.md` word-for-word.
