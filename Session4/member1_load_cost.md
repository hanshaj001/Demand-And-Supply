# Member 1 Report — Load Size and Transport Cost

**Question 1:** Do larger loads really pay less per kg?  
**Dataset:** `demand_supply_data.csv` ($n = 20$ farmers; synthetic practice data)  
**Scope:** Prepare 1–2, Assignment 1.1–1.4, and Finish (Q1) + Recommendation 1

---

## Prepare 1 — Data Check

| Check Item | Result |
| :--- | :--- |
| Rows | **20** (`TF01`–`TF20`) |
| Columns | **6** (`farmer_id`, `village`, `buyer_type`, `transported_kg`, `transport_cost_per_kg`, `sold_kg`) |
| Blank cells | **0** |
| Duplicate `farmer_id` rows | **0** |
| Simple mean of `transport_cost_per_kg` | **NPR 4.30 / kg** (`4.299`) |
| Table 1 weighted transport cost | **NPR 4.04 / kg** (`4.039`) |

**Why the simple mean differs from Table 1:** The simple mean (**NPR 4.30/kg**) averages the 20 rows equally, giving every farmer the same weight regardless of shipment size. Table 1's **NPR 4.04/kg** is a weighted average (total transport cost divided by total transported weight), so larger loads—which tend to have lower cost per kg—count for more and pull the overall average down.

---

## Prepare 2 — Three Farmer Explanations

- **TF16:** Farmer TF16 in Dhunibesi sells to a wholesaler and transported 732 kg at NPR 2.66/kg for a total trip cost of about NPR 1,947 (NPR 1,947.12), with 452 kg recorded as sold.
- **TF03:** Farmer TF03 in Dhunibesi sells to a collector and transported 155 kg at NPR 4.26/kg for a total trip cost of about NPR 660 (NPR 660.30), with 544 kg recorded as sold.
- **TF11:** Farmer TF11 in Dhunibesi sells to a wholesaler and transported 124 kg at NPR 3.47/kg for a total trip cost of about NPR 430 (NPR 430.28), yet recorded 490 kg as sold—a mismatch where recorded sales exceed the transported quantity by 366 kg, which cannot occur for the same single load.

---

## Assignment 1.1 — Prediction Sketch and Reason

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 680 320" width="680" height="320" style="background:#ffffff; border:1px solid #d1d5db; border-radius:6px; font-family:Arial, Helvetica, sans-serif;">
  <!-- Title -->
  <text x="340" y="24" text-anchor="middle" font-size="13" font-weight="bold" fill="#1f2937">Prediction Sketch: Expected Relationship Between Load Size and Cost per kg</text>

  <!-- Axes -->
  <line x1="80" y1="260" x2="620" y2="260" stroke="#6b7280" stroke-width="1.5"/>
  <line x1="80" y1="50" x2="80" y2="260" stroke="#6b7280" stroke-width="1.5"/>

  <!-- Axis Labels -->
  <text x="350" y="294" text-anchor="middle" font-size="12" font-weight="bold" fill="#1f2937">Transported (kg) — Smaller to Larger Load</text>
  <text x="28" y="155" text-anchor="middle" font-size="12" font-weight="bold" fill="#1f2937" transform="rotate(-90 28 155)">Cost per kg (NPR)</text>

  <!-- Qualitative Ticks -->
  <text x="115" y="276" text-anchor="middle" font-size="10.5" fill="#6b7280">Small load</text>
  <text x="580" y="276" text-anchor="middle" font-size="10.5" fill="#6b7280">Large load</text>
  <text x="72" y="72" text-anchor="end" font-size="10.5" fill="#6b7280">High</text>
  <text x="72" y="248" text-anchor="end" font-size="10.5" fill="#6b7280">Low</text>

  <!-- Expected Downward Trend -->
  <line x1="120" y1="85" x2="575" y2="225" stroke="#dc2626" stroke-width="2.5" stroke-dasharray="7,5"/>
  <circle cx="155" cy="98" r="5" fill="#dc2626" opacity="0.75"/>
  <circle cx="240" cy="126" r="5" fill="#dc2626" opacity="0.75"/>
  <circle cx="345" cy="152" r="5" fill="#dc2626" opacity="0.75"/>
  <circle cx="450" cy="188" r="5" fill="#dc2626" opacity="0.75"/>
  <circle cx="545" cy="215" r="5" fill="#dc2626" opacity="0.75"/>

  <!-- Annotation -->
  <text x="360" y="132" font-size="11.5" font-weight="bold" fill="#b91c1c">Expected downward slope</text>
  <text x="360" y="148" font-size="10.5" fill="#4b5563">Larger load → lower cost per kg</text>
</svg>

**Reason:** A transport trip involves fixed costs (such as vehicle hire, driver, and fuel); spreading those fixed trip costs across more kilograms reduces the transport cost per kg.

---

## Assignment 1.2 — Scatter Plot: `transported_kg` vs. `transport_cost_per_kg`

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 680 400" width="680" height="400" style="background:#ffffff; border:1px solid #d1d5db; border-radius:6px; font-family:Arial, Helvetica, sans-serif;">
  <!-- Title -->
  <text x="340" y="22" text-anchor="middle" font-size="13" font-weight="bold" fill="#1f2937">Figure 2. Load size and cost per kg, all 20 farmers</text>

  <!-- Legend -->
  <circle cx="235" cy="40" r="5" fill="#dc2626"/>
  <text x="245" y="44" font-size="11" fill="#374151">Farmer (n = 20)</text>
  <line x1="360" y1="40" x2="390" y2="40" stroke="#6b7280" stroke-width="1.5" stroke-dasharray="5,4"/>
  <text x="396" y="44" font-size="11" fill="#374151">Linear trend (r = −0.50)</text>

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

  <!-- Overall Linear Trendline -->
  <line x1="159.9" y1="151.4" x2="600.7" y2="222.6" stroke="#6b7280" stroke-width="1.5" stroke-dasharray="6,4"/>

  <!-- All 20 Farmers -->
  <g fill="#dc2626" stroke="#ffffff" stroke-width="0.9">
    <circle cx="276.6" cy="112.4" r="5.5"/> <!-- TF01 (285, 6.39) -->
    <circle cx="208.5" cy="137.3" r="5.5"/> <!-- TF02 (191, 5.69) -->
    <circle cx="182.4" cy="188.2" r="5.5"/> <!-- TF03 (155, 4.26) -->
    <circle cx="477.4" cy="151.5" r="5.5"/> <!-- TF04 (562, 5.29) -->
    <circle cx="358.6" cy="222.1" r="5.5"/> <!-- TF05 (398, 3.31) -->
    <circle cx="563.0" cy="206.4" r="5.5"/> <!-- TF06 (680, 3.75) -->
    <circle cx="499.9" cy="228.8" r="5.5"/> <!-- TF07 (593, 3.12) -->
    <circle cx="474.6" cy="231.3" r="5.5"/> <!-- TF08 (558, 3.05) -->
    <circle cx="527.5" cy="232.1" r="5.5"/> <!-- TF09 (631, 3.03) -->
    <circle cx="296.2" cy="225.6" r="5.5"/> <!-- TF10 (312, 3.21) -->
    <circle cx="159.9" cy="216.4" r="5.5"/> <!-- TF11 (124, 3.47) -->
    <circle cx="347.7" cy="145.8" r="5.5"/> <!-- TF12 (383, 5.45) -->
    <circle cx="247.6" cy="126.2" r="5.5"/> <!-- TF13 (245, 6.00) -->
    <circle cx="490.5" cy="183.2" r="5.5"/> <!-- TF14 (580, 4.40) -->
    <circle cx="241.8" cy="126.6" r="5.5"/> <!-- TF15 (237, 5.99) -->
    <circle cx="600.7" cy="245.2" r="5.5"/> <!-- TF16 (732, 2.66) -->
    <circle cx="332.4" cy="218.5" r="5.5"/> <!-- TF17 (362, 3.41) -->
    <circle cx="453.5" cy="216.4" r="5.5"/> <!-- TF18 (529, 3.47) -->
    <circle cx="319.4" cy="126.6" r="5.5"/> <!-- TF19 (344, 5.99) -->
    <circle cx="526.8" cy="196.1" r="5.5"/> <!-- TF20 (630, 4.04) -->
  </g>
</svg>

**Interpretation:** The dashed trendline slopes downward, showing that larger loads tend to go with lower transport cost per kg. However, the points are widely scattered around the line—forming an upper band and a lower band—indicating that load size alone does not account for most of the cost variation.

---

## Assignment 1.3 — Correlation Analysis (All 20 Farmers)

- **Excel formula:** `=CORREL(D2:D21, E2:E21)`
- **Python function:** `pearsonr(data["transported_kg"], data["transport_cost_per_kg"])`

| Metric | Value | Interpretation |
| :--- | :---: | :--- |
| Pearson's $r$ | **−0.50** (`−0.5000`) | Moderate negative linear association |
| $p$-value | **0.02** (`0.0248`) | Statistically significant ($p < 0.05$) |
| Sample size ($n$) | **20** | All 20 farmers (`TF01`–`TF20`) |
| Coefficient of determination ($r^2$) | **0.25** (`25%`) | Load size is associated with 25% of the variation in cost per kg |

**Interpretation:** Across all 20 farmers, larger transported loads are moderately and significantly associated with lower transport cost per kg ($r = -0.50$, $p = 0.02$). Because $r^2 = 0.25$, 75% of the variation in cost per kg remains unexplained by load size alone, pointing to other factors (including village differences).

---

## Assignment 1.4 — Other Factors That May Explain Transport Cost

- **Distance:** Longer routes to market typically carry higher fuel and freight charges per kg.
- **Road conditions:** Rough, steep, or damaged roads increase travel time, wear, and transport rates.
- **Vehicle type:** Larger trucks vs. smaller vans or pickups have different capacity and per-kg operating costs.
- **Route:** Specific corridors and highway access affect transport availability and pricing.
- **Trip sharing:** Farmers who share a vehicle load with neighbors can split fixed trip costs.
- **Bargaining:** Individual negotiation with transporters or buyers changes the final rate paid per kg.

---

## Finish (Q1) + Recommendation 1 — Q1 Interpretation and Wording Edit

**Q1 Interpretation:** Across the 20 farmers in `demand_supply_data.csv`, larger transported load size **is associated with** lower transport cost per kg ($r = -0.50$, $p = 0.02$, $n = 20$), consistent with a moderate negative relationship. However, load size is associated with only 25% of the variation in unit transport cost ($r^2 = 0.25$), and correlation does not establish that load size causes lower rates because untested factors such as village, distance, vehicle type, road conditions, trip sharing, and bargaining may also be involved.

**Recommendation 1 — Wording Edit:**

| Version | Statement |
| :--- | :--- |
| **Earlier review wording (causal — replace)** | Shipment size *"strongly affects"* unit transport cost. |
| **Revised wording (non-causal — approved)** | Shipment size *"is associated with"* unit transport cost. |
