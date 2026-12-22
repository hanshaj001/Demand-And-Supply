# Member 1 — Load Size and Transport Cost Report

**Research Question (Q1):** Do larger loads really pay less per kg?  
**Source File:** `demand_supply_data.csv` ($n = 20$ farmers; synthetic practice data)  
**Covered Deliverables:** Prepare 1–2, Assignment 1.1–1.4, Finish (Q1) + Recommendation 1

---

## Prepare 1 — Data Check Note

Inspecting `demand_supply_data.csv` confirms that the working table is structurally complete and ready for analysis:

| Verification Check | Observed Result | Detail |
| :--- | :--- | :--- |
| Row count | **20 rows** | One record per farmer (`TF01` through `TF20`) |
| Column count | **6 columns** | `farmer_id`, `village`, `buyer_type`, `transported_kg`, `transport_cost_per_kg`, `sold_kg` |
| Blank / missing cells | **0 blanks** | All 120 cells contain valid entries |
| Duplicate records | **0 duplicates** | Every `farmer_id` appears exactly once |
| Simple (unweighted) mean cost | **NPR 4.30 / kg** | Sum of `transport_cost_per_kg` ($\text{NPR } 85.98$) $\div 20 = 4.2990$ |
| Table 1 weighted mean cost | **NPR 4.04 / kg** | Total transport spend ($\sum \text{transported\_kg} \times \text{cost/kg} = \text{NPR } 34{,}456.30$) $\div 8{,}531\text{ kg} = 4.0390$ |

**Why the simple mean differs from Table 1:** Taking a straight average of the `transport_cost_per_kg` column (**NPR 4.30/kg**) gives a 124 kg shipment the exact same weight as a 732 kg shipment. Table 1's **NPR 4.04/kg** divides total transport spending by total transported kilograms, so heavier loads—which generally pay less per kg—carry more weight and pull the volume-weighted average down by NPR 0.26/kg.

---

## Prepare 2 — Three Farmer Explanations

1. **TF16:** Operating from Dhunibesi and selling to a wholesaler, farmer TF16 shipped the largest load in the table—732 kg—at NPR 2.66/kg, paying about NPR 1,947 (NPR 1,947.12) for the trip while recording 452 kg sold.
2. **TF03:** Also based in Dhunibesi but selling to a collector, farmer TF03 moved a much smaller load of 155 kg at a higher unit rate of NPR 4.26/kg, resulting in a total trip cost of roughly NPR 660 (NPR 660.30) alongside 544 kg recorded as sold.
3. **TF11:** Farmer TF11 in Dhunibesi sold to a wholesaler and shipped the smallest load in the dataset—124 kg at NPR 3.47/kg (about NPR 430, or NPR 430.28, for the trip)—yet has 490 kg recorded as sold, an impossible +366 kg surplus over transported weight if both numbers refer to the same single load.

---

## Assignment 1.1 — Pre-Plot Prediction Sketch and Reason

![Assignment 1.1 Prediction Sketch](charts/assignment_1_1_prediction_sketch.png)

**Prediction and Reason:** Before plotting the actual records, the expected relationship is a **downward slope** from left to right: as `transported_kg` increases, `transport_cost_per_kg` should decrease. Because moving a vehicle from farm to market involves largely fixed trip expenses (vehicle hire, driver wage, and base fuel), carrying more kilograms on the same trip divides that fixed cost over a larger volume and reduces the per-kg rate.

---

## Assignment 1.2 — Scatter Plot: `transported_kg` vs. `transport_cost_per_kg`

![Assignment 1.2 Load Size vs Transport Cost per kg](charts/assignment_1_2_load_vs_cost.png)

**Interpretation of the Plot:** Plotting all 20 farmers confirms the expected downward tilt: heavier shipments such as `TF16` (732 kg, NPR 2.66/kg) sit near the bottom right, while lighter loads such as `TF01` (285 kg, NPR 6.39/kg) sit higher on the left. At the same time, the observations spread out vertically into two noticeable horizontal layers—for instance, `TF11` (124 kg, NPR 3.47/kg) pays far less per kg than `TF01` despite moving a smaller load—signaling that another factor besides load size is separating costs.

---

## Assignment 1.3 — Correlation Analysis (All 20 Farmers)

**Reproducible Commands:**
- **Excel:** `=CORREL(D2:D21, E2:E21)`
- **Python:** `from scipy.stats import pearsonr; r, p = pearsonr(data["transported_kg"], data["transport_cost_per_kg"])`

| Statistic | Exact Value | Reported Target | Interpretation |
| :--- | :---: | :---: | :--- |
| Sample size ($n$) | `20` | **20** | All 20 farmers (`TF01`–`TF20`) |
| Mean `transported_kg` ($\bar{x}$) | `426.55 kg` | **426.55 kg** | Range: 124 to 732 kg |
| Mean `transport_cost_per_kg` ($\bar{y}$) | `NPR 4.299/kg` | **NPR 4.30/kg** | Range: NPR 2.66 to 6.39/kg |
| Sum of cross-products $\sum(x-\bar{x})(y-\bar{y})$ | `−2,218.47` | **−2,218.5** | Negative sum confirms downward direction |
| Pearson's $r$ | `−0.5000` | **−0.50** | Moderate negative linear association |
| Two-tailed $p$-value | `0.0248` | **0.02** | Statistically significant at $\alpha = 0.05$ |
| Coefficient of determination ($r^2$) | `0.2500` | **0.25 (25%)** | Load size accounts for 25% of cost-per-kg variance |

**Interpretation:** There is a statistically significant, moderate negative association between load size and unit transport cost ($r = -0.50$, $p = 0.02$, $n = 20$). However, because $r^2 = 0.25$, three-quarters (75%) of the variation in per-kg transport cost is left unexplained by load size alone—reinforcing the visual scatter seen in Assignment 1.2 and motivating the village drill-down in Member 2's report.

---

## Assignment 1.4 — Other Factors That May Explain Transport Cost

Because load size accounts for only 25% of cost-per-kg variation, other operational and geographic variables likely contribute to the remaining spread:

- **Distance to market:** Villages farther from Kathmandu require more fuel and driver hours, raising the baseline rate per kg regardless of shipment size.
- **Road conditions:** Steep grades, unpaved feeder roads, or landslide-prone stretches increase travel time and vehicle wear, pushing freight charges up.
- **Vehicle type:** Transporting produce in a full-size truck versus a smaller pickup or utility van changes capacity and per-kg operating cost.
- **Route:** Direct highway corridors have higher vehicle availability and more competitive pricing than secondary branch routes.
- **Trip sharing:** Farmers who pool produce with neighboring growers split the fixed vehicle cost, lowering their individual cost per kg even on smaller loads.
- **Bargaining power:** Differences in how farmers negotiate with local transporters or buyers can shift the agreed per-kg rate.

---

## Finish (Q1) + Recommendation 1 — Q1 Interpretation and Wording Edit

**Q1 Interpretation:** Across the 20 practice records in `demand_supply_data.csv`, larger shipment size **is associated with** lower transport cost per kg ($r = -0.50$, $p = 0.02$, $n = 20$), showing a moderate negative relationship that meets the standard 0.05 significance threshold. Even so, load size is associated with only 25% of the variation in unit transport cost ($r^2 = 0.25$), and correlation alone cannot establish that larger loads cause lower rates because untested variables—such as village location, distance, road conditions, vehicle type, trip sharing, and bargaining—may also shape what each farmer pays.

**Recommendation 1 — Wording Edit (Non-Causal Phrasing):**

| Source | Phrasing |
| :--- | :--- |
| **Earlier review (causal wording — remove)** | Shipment size *"strongly affects"* unit transport cost. |
| **Revised text (non-causal wording — use)** | Shipment size *"is associated with"* unit transport cost. |
