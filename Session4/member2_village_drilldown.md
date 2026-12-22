# Member 2 Report — Village Drill-Down

**Question 2:** Is it load size, or the village?  
**Dataset:** `demand_supply_data.csv` ($n = 20$ farmers; synthetic practice data)  
**Scope:** Assignment 2.1–2.4, Finish (Q2), and Finish (Limitations) + Recommendation 3

---

## Assignment 2.1 — Village Grouping and Average Cost per kg

- **Excel steps:** Sort `demand_supply_data.csv` via `Data > Sort > village` (A to Z) so **Benighat** occupies rows 2–11 and **Dhunibesi** occupies rows 12–21; compute group means with `=AVERAGEIF(B2:B21, "Benighat", E2:E21)` and `=AVERAGEIF(B2:B21, "Dhunibesi", E2:E21)`.
- **Python code:** `data.groupby("village")["transport_cost_per_kg"].agg(["count", "mean"])`

| Village | Farmers ($n$) | Average Cost per kg (NPR) | Comparison |
| :--- | :---: | :---: | :--- |
| **Benighat** | 10 | **NPR 5.30** (`5.299`) | **+NPR 2.00/kg (+61% higher than Dhunibesi)** |
| **Dhunibesi** | 10 | **NPR 3.30** (`3.299`) | Baseline lower-cost village |
| **All farmers** | **20** | **NPR 4.30** (`4.299`) | Overall unweighted mean |

**Interpretation:** Transport cost per kg differs sharply by village: Benighat farmers pay **NPR 5.30/kg** on average compared with **NPR 3.30/kg** in Dhunibesi—about **61% higher** (`+60.6%`) per kg.

---

## Assignment 2.2 — Grouped Scatter Plot by Village

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 680 400" width="680" height="400" style="background:#ffffff; border:1px solid #d1d5db; border-radius:6px; font-family:Arial, Helvetica, sans-serif;">
  <!-- Title -->
  <text x="340" y="22" text-anchor="middle" font-size="13" font-weight="bold" fill="#1f2937">Figure 3. The same 20 farmers, coloured by village</text>

  <!-- Legend -->
  <circle cx="240" cy="40" r="5" fill="#dc2626"/>
  <text x="250" y="44" font-size="11" fill="#374151">Benighat (n = 10, r = −0.90)</text>
  <circle cx="425" cy="40" r="5" fill="#4b5563"/>
  <text x="435" y="44" font-size="11" fill="#374151">Dhunibesi (n = 10, r = −0.79)</text>

  <!-- Horizontal Gridlines (0 to 8) -->
  <g stroke="#e5e7eb" stroke-width="1">
    <line x1="70" y1="340" x2="650" y2="340"/>
    <line x1="70" y1="268.8" x2="650" y2="268.8"/>
    <line x1="70" y1="197.5" x2="650" y2="197.5"/>
    <line x1="70" y1="126.2" x2="650" y2="126.2"/>
    <line x1="70" y1="55" x2="650" y2="55"/>
  </g>

  <!-- Axes -->
  <line x1="70" y1="340" x2="650" y2="340" stroke="#6b7280" stroke-width="1.2"/>
  <line x1="70" y1="55" x2="70" y2="340" stroke="#6b7280" stroke-width="1.2"/>

  <!-- Y-Axis Labels -->
  <g font-size="11" fill="#4b5563" text-anchor="end">
    <text x="62" y="344">0</text>
    <text x="62" y="272.8">2</text>
    <text x="62" y="201.5">4</text>
    <text x="62" y="130.2">6</text>
    <text x="62" y="59">8</text>
  </g>

  <!-- X-Axis Labels (0 to 800) -->
  <g font-size="11" fill="#4b5563" text-anchor="middle">
    <text x="70" y="358">0</text>
    <text x="142.5" y="358">100</text>
    <text x="215" y="358">200</text>
    <text x="287.5" y="358">300</text>
    <text x="360" y="358">400</text>
    <text x="432.5" y="358">500</text>
    <text x="505" y="358">600</text>
    <text x="577.5" y="358">700</text>
    <text x="650" y="358">800</text>
  </g>

  <!-- Axis Titles -->
  <text x="360" y="384" text-anchor="middle" font-size="12" font-weight="bold" fill="#1f2937">Transported (kg)</text>
  <text x="22" y="198" text-anchor="middle" font-size="12" font-weight="bold" fill="#1f2937" transform="rotate(-90 22 198)">Cost per kg (NPR)</text>

  <!-- Village Linear Trendlines -->
  <line x1="208.5" y1="115.2" x2="563.0" y2="194.3" stroke="#dc2626" stroke-width="1.6" stroke-dasharray="6,4"/>
  <line x1="159.9" y1="204.2" x2="600.7" y2="239.4" stroke="#4b5563" stroke-width="1.6" stroke-dasharray="6,4"/>

  <!-- Benighat Farmers (10, red) -->
  <g fill="#dc2626" stroke="#ffffff" stroke-width="0.9">
    <circle cx="276.6" cy="112.4" r="5.5"/> <!-- TF01 (285, 6.39) -->
    <circle cx="208.5" cy="137.3" r="5.5"/> <!-- TF02 (191, 5.69) -->
    <circle cx="477.4" cy="151.5" r="5.5"/> <!-- TF04 (562, 5.29) -->
    <circle cx="563.0" cy="206.4" r="5.5"/> <!-- TF06 (680, 3.75) -->
    <circle cx="347.7" cy="145.8" r="5.5"/> <!-- TF12 (383, 5.45) -->
    <circle cx="247.6" cy="126.2" r="5.5"/> <!-- TF13 (245, 6.00) -->
    <circle cx="490.5" cy="183.2" r="5.5"/> <!-- TF14 (580, 4.40) -->
    <circle cx="241.8" cy="126.6" r="5.5"/> <!-- TF15 (237, 5.99) -->
    <circle cx="319.4" cy="126.6" r="5.5"/> <!-- TF19 (344, 5.99) -->
    <circle cx="526.8" cy="196.1" r="5.5"/> <!-- TF20 (630, 4.04) -->
  </g>

  <!-- Dhunibesi Farmers (10, dark grey) -->
  <g fill="#4b5563" stroke="#ffffff" stroke-width="0.9">
    <circle cx="182.4" cy="188.2" r="5.5"/> <!-- TF03 (155, 4.26) -->
    <circle cx="358.6" cy="222.1" r="5.5"/> <!-- TF05 (398, 3.31) -->
    <circle cx="499.9" cy="228.8" r="5.5"/> <!-- TF07 (593, 3.12) -->
    <circle cx="474.6" cy="231.3" r="5.5"/> <!-- TF08 (558, 3.05) -->
    <circle cx="527.5" cy="232.1" r="5.5"/> <!-- TF09 (631, 3.03) -->
    <circle cx="296.2" cy="225.6" r="5.5"/> <!-- TF10 (312, 3.21) -->
    <circle cx="159.9" cy="216.4" r="5.5"/> <!-- TF11 (124, 3.47) -->
    <circle cx="600.7" cy="245.2" r="5.5"/> <!-- TF16 (732, 2.66) -->
    <circle cx="332.4" cy="218.5" r="5.5"/> <!-- TF17 (362, 3.41) -->
    <circle cx="453.5" cy="216.4" r="5.5"/> <!-- TF18 (529, 3.47) -->
  </g>
</svg>

**Interpretation:** Colouring the 20 farmers by village immediately splits the plot into two clear downward-sloping lines, with **Benighat** sitting consistently above **Dhunibesi** across load sizes.

---

## Assignment 2.3 — Within-Village Correlation Analysis

- **Excel formulas (after sorting `village` A–Z):**
  - Benighat (rows 2–11): `=CORREL(D2:D11, E2:E11)`
  - Dhunibesi (rows 12–21): `=CORREL(D12:D21, E12:E21)`
- **Python code:** `pearsonr(group["transported_kg"], group["transport_cost_per_kg"])` inside `data.groupby("village")`

| Village | Farmers ($n$) | Pearson's $r$ (Load and Cost) | Average Cost per kg (NPR) |
| :--- | :---: | :---: | :---: |
| **Benighat** | 10 | **−0.90** (`−0.8994`, $p = 0.0004$) | NPR 5.30 |
| **Dhunibesi** | 10 | **−0.79** (`−0.7898`, $p = 0.0066$) | NPR 3.30 |
| **All farmers** | **20** | **−0.50** (`−0.5000`, $p = 0.0248$) | **NPR 4.30** |

**Interpretation:** Inside each village separately, the negative association between load size and transport cost per kg is strong (**Benighat:** $r = -0.90$, $n = 10$; **Dhunibesi:** $r = -0.79$, $n = 10$).

---

## Assignment 2.4 — Overall $r$ vs. Within-Village $r$ Comparison

Running `=CORREL(D2:D21, E2:E21)` across all 20 farmers still gives $r = -0.50$, which is noticeably weaker than both within-village correlations (**Benighat:** $r = -0.90$; **Dhunibesi:** $r = -0.79$). Mixing the two villages—which sit at very different baseline cost levels (NPR 5.30/kg in Benighat vs. NPR 3.30/kg in Dhunibesi)—spread the points vertically and blurred the much tighter downward pattern that holds inside each village. Drilling down by village therefore reveals a stronger load-size relationship that the combined figure had partially hidden.

---

## Finish (Q2) — Q2 Interpretation

**Q2 Interpretation:** Both village and load size matter in `demand_supply_data.csv`: village **is associated with** the baseline transport cost level (Benighat averages NPR 5.30/kg vs. NPR 3.30/kg in Dhunibesi, ~61% higher), while larger load size **is strongly associated with** lower cost per kg inside each village ($r = -0.90$ in Benighat and $r = -0.79$ in Dhunibesi, $n = 10$ each). However, the cause of the village cost gap remains unknown because factors such as distance, road conditions, vehicle type, route, trip sharing, and bargaining have not been tested, and each village has only 10 observations.

---

## Finish (Limitations) + Recommendation 3 — Standalone Limitations Note and Missing Columns

### Limitations Note
- **Synthetic practice data:** All correlation, village drill-down, and file-comparison results come from synthetic practice data (`demand_supply_data.csv`), not verified market facts.
- **Small sample size:** The dataset includes only $n = 20$ farmers overall and $n = 10$ farmers per village, so both overall and village-level findings should be read with care.
- **Unanalyzed crops:** The diagnostic analysis covers tomato loads only (30.13% post-harvest loss); other crops in the post-harvest loss review—cabbage (12.20%), cauliflower (10.92%), and bean (6.98%)—were not analyzed.
- **Price-share comparison caution:** The published farmer share of **44.6%** is a share of the *consumer* price, whereas the **66%** figure is a share of the same-day *wholesale* price; the two figures measure different market levels and must not be compared directly.
- **Unresolved quantity mismatch:** The report records **7,379 kg sold** against **8,531 kg transported**, leaving an unresolved **1,152 kg** mismatch across the selling-price and transport files.
- **Non-causal methods:** Correlation and drill-down show associations, not cause and effect; the reasons behind village cost differences remain untested.

### Recommendation 3 — Missing Columns to Collect Next
To enable accurate load matching across files and test why village transport costs differ, future data collection should record:
- `load_id`
- `date`
- `distance`
- `vehicle_type`
