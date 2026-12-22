# Member 2 — Village Drill-Down Report

**Research Question (Q2):** Is it load size, or the village?  
**Source File:** `demand_supply_data.csv` ($n = 20$ farmers; synthetic practice data)  
**Covered Deliverables:** Assignment 2.1–2.4, Finish (Q2), Finish (Limitations) + Recommendation 3

---

## Assignment 2.1 — Village Grouping and Average Cost per kg

**Reproducible Steps:**
- **Excel:** Sort `demand_supply_data.csv` by `village` (`Data > Sort > village`, A to Z) so **Benighat** sits in rows `2–11` and **Dhunibesi** sits in rows `12–21`; then compute means with `=AVERAGEIF(B2:B21, "Benighat", E2:E21)` and `=AVERAGEIF(B2:B21, "Dhunibesi", E2:E21)`.
- **Python:** `data.groupby("village")["transport_cost_per_kg"].agg(["count", "mean", "min", "max"])`

| Village | Excel Row Range (Sorted A–Z) | Farmers ($n$) | Cost Range (NPR/kg) | Average Cost per kg (NPR) | Gap vs. Dhunibesi |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Benighat** | Rows 2–11 (`TF01, TF02, TF04, TF06, TF12, TF13, TF14, TF15, TF19, TF20`) | **10** | 3.75 – 6.39 | **NPR 5.30** (`5.299`) | **+NPR 2.00/kg (~61% higher)** |
| **Dhunibesi** | Rows 12–21 (`TF03, TF05, TF07, TF08, TF09, TF10, TF11, TF16, TF17, TF18`) | **10** | 2.66 – 4.26 | **NPR 3.30** (`3.299`) | Baseline |
| **All farmers** | Rows 2–21 | **20** | 2.66 – 6.39 | **NPR 4.30** (`4.299`) | Overall unweighted mean |

**Interpretation:** Grouping by village exposes a sharp baseline divide: farmers in **Benighat** pay an average of **NPR 5.30/kg**, whereas farmers in **Dhunibesi** pay **NPR 3.30/kg**. That NPR 2.00/kg difference means Benighat's average unit transport cost is **60.6% (~61%) higher** than Dhunibesi's, with almost no overlap between the two villages' cost ranges.

---

## Assignment 2.2 — Grouped Scatter Plot by Village

![Assignment 2.2 Load Size vs Transport Cost per kg by Village](charts/assignment_2_2_village_load_vs_cost.png)

**Interpretation of the Plot:** Coloring the 20 observations by village immediately explains the two horizontal layers observed in Member 1's overall scatter plot: every point in the upper layer belongs to **Benighat**, and every point in the lower layer belongs to **Dhunibesi**. Both villages exhibit a clean, tight downward slope of their own, showing that cost per kg drops steadily as load size rises within each location—just starting from a much higher cost tier in Benighat.

---

## Assignment 2.3 — Within-Village Correlation Analysis

**Reproducible Commands (after sorting `village` A–Z):**
- **Excel:** Benighat `=CORREL(D2:D11, E2:E11)` | Dhunibesi `=CORREL(D12:D21, E12:E21)`
- **Python:** `for village, group in data.groupby("village"): r, p = pearsonr(group["transported_kg"], group["transport_cost_per_kg"])`

| Village | Farmers ($n$) | Pearson's $r$ (Exact) | Reported $r$ | $p$-value | $r^2$ (Variance Associated) | Average Cost per kg |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Benighat** | **10** | `−0.8994` | **−0.90** | `0.0004` | `0.81` (81%) | NPR 5.30 |
| **Dhunibesi** | **10** | `−0.7898` | **−0.79** | `0.0066` | `0.62` (62%) | NPR 3.30 |
| **All farmers (pooled)** | **20** | `−0.5000` | **−0.50** | `0.0248` | `0.25` (25%) | NPR 4.30 |

**Interpretation:** Separating the two villages reveals strong, statistically significant negative linear associations inside both locations—**Benighat** reaches $r = -0.90$ ($n = 10$, $r^2 = 0.81$) and **Dhunibesi** reaches $r = -0.79$ ($n = 10$, $r^2 = 0.62$).

---

## Assignment 2.4 — Comparison of Overall $r$ vs. Within-Village $r$

Running `=CORREL(D2:D21, E2:E21)` across all 20 farmers yields an overall correlation of **$r = -0.50$**, which is substantially weaker than the correlations computed inside each village (**Benighat:** $r = -0.90$; **Dhunibesi:** $r = -0.79$). Because Benighat and Dhunibesi sit at very different baseline cost levels (NPR 5.30/kg vs. NPR 3.30/kg) while spanning similar load ranges, pooling them together stretches the scatter vertically around a single trendline and blurs the much tighter downward relationship present within each village. Drilling down by village removes that between-village offset and uncovers how closely load size tracks transport cost per kg among farmers from the same community.

---

## Finish (Q2) — Q2 Interpretation

**Q2 Interpretation:** In `demand_supply_data.csv`, both village and load size matter: village location **is associated with** the baseline cost level (Benighat averages NPR 5.30/kg versus NPR 3.30/kg in Dhunibesi, roughly 61% higher), while larger load size **is strongly associated with** lower transport cost per kg inside each village ($r = -0.90$ in Benighat and $r = -0.79$ in Dhunibesi, $n = 10$ per village). Even so, the underlying cause of the village cost gap remains unknown because candidate factors—such as distance, road conditions, vehicle type, route, trip sharing, and bargaining—were not recorded or tested, and small village subsamples ($n = 10$) warrant cautious interpretation.

---

## Finish (Limitations) + Recommendation 3 — Standalone Limitations Note and Missing Columns

### Limitations Note (Based Directly on the Report)
- **Synthetic practice data:** All correlation, village drill-down, and file-comparison numbers come from synthetic practice data rather than verified field or market measurements.
- **Small sample size:** Only $n = 20$ farmers are included overall and just $n = 10$ per village, so subgroup patterns could shift with a larger real-world sample.
- **Unanalyzed crops:** While the earlier review documented post-harvest losses across four crops, this diagnostic analysis examines only **tomato** (30.13% loss); **cabbage** (12.20%), **cauliflower** (10.92%), and **bean** (6.98%) were not investigated further.
- **Non-comparable price-share benchmarks:** The cited published farmer share of **44.6%** measures the farmer's share of the *consumer* price, whereas the **66%** review figure measures the farmer's share of the same-day *wholesale* price; because they use different denominators, they must not be compared directly.
- **Unresolved quantity mismatch:** Across the selling-price and transport files summarized in the report, recorded sales total **7,379 kg** against **8,531 kg** transported—leaving an unresolved **1,152 kg** discrepancy that prevents reliable merging until verified.
- **Non-causal methods:** Correlation and group drill-down identify statistical associations and group-level differences, not causal mechanisms.

### Recommendation 3 — Missing Columns to Collect Next

| Missing Column | Why It Must Be Collected |
| :--- | :--- |
| **`load_id`** | Links each transported shipment directly to its corresponding sales record so files can be matched unambiguously. |
| **`date`** | Confirms whether transported and sold quantities belong to the same day/trip and separates seasonal price or rate shifts. |
| **`distance`** | Tests how much of the ~61% Benighat–Dhunibesi unit cost gap is associated with route length to market. |
| **`vehicle_type`** | Tests whether differences in truck vs. smaller vehicle use account for unit cost differences across villages and loads. |
