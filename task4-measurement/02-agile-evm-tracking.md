# Agile Earned Value Management (Agile EVM) Tracking (Irwanshah)

## 5.5.1 Scenario Definition and Honesty Declaration
Write this explicitly in the report: Vialing's internal budgets and sprint cost accounts are confidential and unavailable. Therefore, Agile EVM is demonstrated on a **realistic modeled 8-sprint SPI pilot scenario** (implementing IP1–IP6 on a SkyCMS release increment — directly connecting Task 4 numbers to Task 2/3!). State Budget at Completion (BAC), sprint cost basis and how PV/EV/AC are defined in monetary units (RM).

- Budget at Completion (BAC) in bundled `data/evm_sprints.csv` = **8 sprints × RM 15,000 planned PV = RM 120,000** (adjust numbers freely on your branch and rerun script — update text to match script output!).
- **PV (Planned Value)** = budgeted cost of work scheduled to be completed by the Status Date (`BCWS`).
- **EV (Earned Value)** = budgeted cost of work **actually completed** to definition-of-done standard (`BCWP` — sum of planned value of finished backlog items/IP work packages, never % guesswork). Week 12 rule: incomplete tasks earn 0% (or explicit 0/100 rule — state which you use; 0/100 is cleanest).
- **AC (Actual Cost)** = actual expenditure incurred to perform the work up to Status Date (person-day labor cost + CI/tooling cost in RM).
- **All three measured at the exact same Status Date** (Week 12 slide 29).

## 5.5.2 Formulas Applied (Week 12 slides 30–32)
- `SV = EV − PV` (`SV < 0` = behind schedule; `SV > 0` = ahead)
- `CV = EV − AC` (`CV < 0` = over budget; `CV > 0` = under budget)
- `SPI = EV / PV` (`SPI < 1` = progressing slower than scheduled rate — Week 12 example: SPI = 0.90 means progressing at 90% of scheduled rate)
- `CPI = EV / AC` (`CPI < 1` = over budget — Week 12 example: CPI = 0.85 means earning only RM 0.85 of value per RM 1.00 spent)
- Forecast bridge: `EAC = BAC / CPI` (Week 12 CPI card links CPI to Estimate at Completion).
- Optional bonus (Week 12 slide 33 **Earned Schedule**, 2–3 lines only): mention that traditional SV in currency approaches 0 at project end and Earned Schedule measures schedule variance in time units (`SV_t = ES − AT`, `SPI_t = ES / AT`) — shows mastery of Week 12 without distracting from required SV.

## 5.5.3 Execution Steps for Team
1. Review/edit `data/evm_sprints.csv` (make the numbers tell a coherent story: e.g., S1–S3 slightly behind schedule because teams learn CI/RTM practices → negative SV; S4–S5 corrective PDCA actions introduced after retrospective; S6–S8 catch up toward PV → SV moves toward zero, and AC discipline improves CPI). That's a great narrative linking IDEAL Acting + PDCA Check/Act!
2. Run `python scripts/evm_calc.py`.
3. Copy verified table from `outputs/evm_summary.md` into the report and insert **both** charts:
   - `outputs/burnup_chart.svg` (PV, EV, AC lines — rubric explicitly names Burn-Up charts)
   - `outputs/burndown_chart.svg` (remaining planned vs remaining earned value — brief names Burn-Up / Burn-Down)
   - Explain what divergence between EV line and PV line in Burn-Up means in plain terms (horizontal distance = schedule slip, vertical gap = schedule variance in budget terms).
4. Write 1 paragraph per phase of chart (initial lag → corrective action → recovery or remaining gap) citing exact SV, CV, SPI, CPI values computed by script (never eyeball numbers from chart).

## 5.5.4 Worked Results Table Placeholder (regenerate from script)
| Status Date (Sprint) | PV (RM) | EV (RM) | AC (RM) | SV = EV − PV (RM) | CV = EV − AC (RM) | SPI | CPI | Management Interpretation & Action |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| S1 | 15,000 | 12,000 | 14,000 | -3,000 | -2,000 | 0.80 | 0.86 | Behind schedule & over budget (example row from template CSV — verify by running script) |
| [S2–S8] | | | | | | | | |

Final summary line: Total BAC = RM 120,000; at S8 cumulative EV = [RM ...], cumulative PV = [RM ...], cumulative AC = [RM ...] -> SV = [RM ...], CV = [RM ...], SPI = [...], CPI = [...], EAC = [RM ...].
