# Member 3 — Consistency Audit Report

**Research Question (Q3):** Do the selling-price and transport files describe the same loads?  
**Source File:** `demand_supply_data.csv` ($n = 20$ farmers; synthetic practice data)  
**Covered Deliverables:** Assignment 3.1–3.5, Recommendation 4 (`Data_Quality.md`), Finish (Q3) + Recommendation 2

---

## Assignment 3.1 — Scatter Plot: `transported_kg` vs. `sold_kg`

![Assignment 3.1 Transported vs Sold Quantities](charts/assignment_3_1_transported_vs_sold.png)

**Interpretation of the Plot:** If `transported_kg` (from the transport file) and `sold_kg` (from the selling-price file) tracked the same physical shipments, every farmer's dot would cluster near or slightly below the dashed `sold = transported` diagonal line (allowing for transit loss). Instead, the points scatter widely across the chart, and **8 of the 20 farmers** fall clearly above the diagonal line inside the shaded over-sold region—meaning their recorded sales exceed the quantity recorded as transported.

---

## Assignment 3.2 — Correlation Analysis (`transported_kg` vs. `sold_kg`)

**Reproducible Commands:**
- **Excel:** `=CORREL(D2:D21, F2:F21)`
- **Python:** `from scipy.stats import pearsonr; r, p = pearsonr(data["transported_kg"], data["sold_kg"])`

| Statistic | Exact Value | Reported Target | Interpretation |
| :--- | :---: | :---: | :--- |
| Sample size ($n$) | `20` | **20** | All 20 farmers (`TF01`–`TF20`) |
| Mean `transported_kg` ($\bar{x}$) | `426.55 kg` | **426.55 kg** | Total transported: 8,531 kg |
| Mean `sold_kg` ($\bar{y}$) | `368.95 kg` | **368.95 kg** | Total sold: 7,379 kg |
| Pearson's $r$ | `−0.3200` | **−0.32** | Weak negative linear association (opposite of match expectation) |
| Two-tailed $p$-value | `0.1690` | **0.17** | **Not significant** ($p \ge 0.05$) |

**Interpretation:** Matched shipment records should yield a strong positive correlation near $+1$. Finding $r = -0.32$ ($p = 0.17$, $n = 20$) shows no statistically significant positive alignment between transported and sold volumes across the 20 farmers, failing the consistency check required before combining the two source files.

---

## Assignment 3.3 — Filtered Over-Sold Rows (`sold_kg > transported_kg`)

Filtering `demand_supply_data.csv` for every row where `sold_kg > transported_kg` returns **8 farmers** with a combined positive discrepancy of **+1,437 kg**:

| Farmer ID | Village | Buyer Type | `transported_kg` | `sold_kg` | `sold_kg − transported_kg` (kg) | Over-Sold (%) |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: |
| **TF02** | Benighat | Cooperative | 191 | 480 | **+289** | +151.3% |
| **TF03** | Dhunibesi | Collector | 155 | 544 | **+389** | +251.0% |
| **TF10** | Dhunibesi | Wholesaler | 312 | 379 | **+67** | +21.5% |
| **TF11** | Dhunibesi | Wholesaler | 124 | 490 | **+366** | +295.2% |
| **TF12** | Benighat | Cooperative | 383 | 404 | **+21** | +5.5% |
| **TF13** | Benighat | Collector | 245 | 369 | **+124** | +50.6% |
| **TF15** | Benighat | Wholesaler | 237 | 381 | **+144** | +60.8% |
| **TF17** | Dhunibesi | Collector | 362 | 399 | **+37** | +10.2% |
| **Total (8 farmers)** | — | — | **2,009** | **3,446** | **+1,437** | **+71.5%** |

**Interpretation:** Forty percent of the sample (8 of 20 farmers) shows more tomatoes sold than transported—led by extreme jumps on `TF03` (+389 kg), `TF11` (+366 kg), and `TF02` (+289 kg). Because these 8 rows appear across all three buyer types and both villages, the mismatch is a structural file-alignment issue rather than a single isolated typo.

---

## Assignment 3.4 — Buyer Comparison Table (`buyer_type` Drill-Down)

**Reproducible Commands:**
- **Excel:** `=SUMIF(C2:C21, "Wholesaler", D2:D21)` (transported) and `=SUMIF(C2:C21, "Wholesaler", F2:F21)` (sold), repeated for `"Collector"` and `"Cooperative"`.
- **Python:** `data.groupby("buyer_type")[["transported_kg", "sold_kg"]].sum()`

| Buyer Type | Farmers ($n$) | `transported_kg` (kg) | `sold_kg` (kg) | Difference (`sold − transported`, kg) | Difference (%) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Wholesaler** | **11** | 5,051 | 3,783 | **−1,268** | −25.10% |
| **Collector** | **5** | 2,000 | 2,070 | **+70** | +3.50% |
| **Cooperative** | **4** | 1,480 | 1,526 | **+46** | +3.11% |
| **Total** | **20** | **8,531** | **7,379** | **−1,152** | **−13.50%** |

**Interpretation:** Drilling down by `buyer_type` pinpoints where the net deficit sits. **Collector** (+70 kg, +3.50%) and **Cooperative** (+46 kg, +3.11%) totals nearly balance within 4% at the group level, whereas **Wholesaler** records show **1,268 kg less sold than transported** (−25.10%), driving the entire net −1,152 kg gap. Any file audit must therefore begin with Wholesaler transactions.

---

## Assignment 3.5 + Recommendation 4 — Unresolved Mismatches Log (`Data_Quality.md`)

All unresolved discrepancies have been logged verbatim in [Data_Quality.md](Data_Quality.md) and summarized below **without editing or deleting any values in `demand_supply_data.csv`**:

| Log ID | Mismatch / Gap Category | Affected Scope | Verified Figures | Audit Status |
| :--- | :--- | :--- | :--- | :--- |
| **DQ-01** | Total quantity gap | All 20 rows (`TF01`–`TF20`) | `8,531 kg` transported vs. `7,379 kg` sold (**−1,152 kg** net gap) | Unresolved — CSV untouched |
| **DQ-02** | Wholesaler quantity gap | Wholesaler group ($n = 11$) | `5,051 kg` transported vs. `3,783 kg` sold (**−1,268 kg** gap) | Unresolved — check first |
| **DQ-03** | Collector & Cooperative group gaps | Collector ($n = 5$); Cooperative ($n = 4$) | Collector: `2,000` vs. `2,070 kg` (**+70 kg**); Cooperative: `1,480` vs. `1,526 kg` (**+46 kg**) | Unresolved — CSV untouched |
| **DQ-04** | Over-sold rows (`sold_kg > transported_kg`) | 8 farmers (`TF02`, `TF03`, `TF10`, `TF11`, `TF12`, `TF13`, `TF15`, `TF17`) | `TF02` (+289), `TF03` (+389), `TF10` (+67), `TF11` (+366), `TF12` (+21), `TF13` (+124), `TF15` (+144), `TF17` (+37) kg | Unresolved — CSV untouched |
| **DQ-05** | Missing dates and load IDs | All 20 rows in `demand_supply_data.csv` | No `date` column and no `load_id` column (nor trip or buyer ID keys) to verify whether transported and sold records cover the same loads | Unresolved — fields missing |

---

## Finish (Q3) + Recommendation 2 — Q3 Interpretation and File-Merge Rule

**Q3 Interpretation:** Across the 20 farmers in `demand_supply_data.csv`, `transported_kg` **is not positively associated with** `sold_kg` ($r = -0.32$, $p = 0.17$, $n = 20$): eight farmers record higher sales than transported weight (+1,437 kg combined), and overall sales fall 1,152 kg short of transported volume, concentrated in the Wholesaler group (−1,268 kg across $n = 11$). Because this weak, non-significant association does not establish why the numbers diverge—they may reflect separate trips, different dates, or mismatched recording scopes—**do not combine the two files yet**; verify dates, units, trips, and buyer IDs first, starting with Wholesalers.
