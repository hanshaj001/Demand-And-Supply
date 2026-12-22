# Consistency Audit Report — Question 3: Do Transported and Sold Quantities Match?

**Dataset:** `demand_supply_data.csv` ($n = 20$ farmers; synthetic practice data)  
**Scope:** Assignment 3 (3.1–3.5), Recommendation 2, Recommendation 4, and Finish (Q3)

---

## Assignment 3.1 — Scatter Plot: `transported_kg` vs. `sold_kg`

The scatter plot below plots `transported_kg` on the X-axis against `sold_kg` on the Y-axis with a dashed `sold = transported` diagonal line. Points above the dashed line represent farmers whose recorded `sold_kg` exceeds `transported_kg` and are highlighted in red (**Sold more**), matching Figure 4.

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 680 400" width="680" height="400" style="background:#ffffff; border:1px solid #d1d5db; border-radius:6px; font-family:Arial, Helvetica, sans-serif;">
  <!-- Title -->
  <text x="340" y="22" text-anchor="middle" font-size="13" font-weight="bold" fill="#1f2937">Figure 4. Transported and sold quantities (dashed line: sold = transported)</text>

  <!-- Legend -->
  <circle cx="215" cy="40" r="5" fill="#dc2626"/>
  <text x="225" y="44" font-size="11" fill="#374151">Sold more (n = 8)</text>
  <circle cx="345" cy="40" r="5" fill="#4b5563"/>
  <text x="355" y="44" font-size="11" fill="#374151">Sold less (n = 12)</text>
  <line x1="470" y1="40" x2="496" y2="40" stroke="#6b7280" stroke-width="1.5" stroke-dasharray="5,4"/>
  <text x="502" y="44" font-size="11" fill="#374151">sold = transported</text>

  <!-- Horizontal Gridlines & Y-Axis Ticks (0 to 600) -->
  <g stroke="#e5e7eb" stroke-width="1">
    <line x1="70" y1="340" x2="650" y2="340"/>
    <line x1="70" y1="292.5" x2="650" y2="292.5"/>
    <line x1="70" y1="245" x2="650" y2="245"/>
    <line x1="70" y1="197.5" x2="650" y2="197.5"/>
    <line x1="70" y1="150" x2="650" y2="150"/>
    <line x1="70" y1="102.5" x2="650" y2="102.5"/>
    <line x1="70" y1="55" x2="650" y2="55"/>
  </g>

  <!-- Axes -->
  <line x1="70" y1="340" x2="650" y2="340" stroke="#6b7280" stroke-width="1.2"/>
  <line x1="70" y1="55" x2="70" y2="340" stroke="#6b7280" stroke-width="1.2"/>

  <!-- Y-Axis Labels -->
  <g font-size="11" fill="#4b5563" text-anchor="end">
    <text x="62" y="344">0</text>
    <text x="62" y="296.5">100</text>
    <text x="62" y="249">200</text>
    <text x="62" y="201.5">300</text>
    <text x="62" y="154">400</text>
    <text x="62" y="106.5">500</text>
    <text x="62" y="59">600</text>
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
  <text x="22" y="198" text-anchor="middle" font-size="12" font-weight="bold" fill="#1f2937" transform="rotate(-90 22 198)">Sold (kg)</text>

  <!-- Dashed Diagonal Line: sold = transported (0,0) to (600,600) -->
  <line x1="70" y1="340" x2="505" y2="55" stroke="#6b7280" stroke-width="1.5" stroke-dasharray="6,4"/>

  <!-- Points Below Diagonal Line: Sold less (12 farmers) -->
  <g fill="#4b5563">
    <circle cx="276.6" cy="233.1" r="5"/> <!-- TF01 (285, 225) -->
    <circle cx="477.4" cy="187.1" r="5"/> <!-- TF04 (562, 322) -->
    <circle cx="358.6" cy="181.3" r="5"/> <!-- TF05 (398, 334) -->
    <circle cx="563.0" cy="121.0" r="5"/> <!-- TF06 (680, 461) -->
    <circle cx="499.9" cy="150.9" r="5"/> <!-- TF07 (593, 398) -->
    <circle cx="474.6" cy="198.9" r="5"/> <!-- TF08 (558, 297) -->
    <circle cx="527.5" cy="183.7" r="5"/> <!-- TF09 (631, 329) -->
    <circle cx="490.5" cy="236.9" r="5"/> <!-- TF14 (580, 217) -->
    <circle cx="600.7" cy="125.3" r="5"/> <!-- TF16 (732, 452) -->
    <circle cx="453.5" cy="234.6" r="5"/> <!-- TF18 (529, 222) -->
    <circle cx="319.4" cy="188.0" r="5"/> <!-- TF19 (344, 320) -->
    <circle cx="526.8" cy="170.9" r="5"/> <!-- TF20 (630, 356) -->
  </g>

  <!-- Points Above Diagonal Line: Sold more (8 farmers, highlighted) -->
  <g fill="#dc2626" stroke="#ffffff" stroke-width="0.8">
    <circle cx="208.5" cy="112.0" r="5.5"/> <!-- TF02 (191, 480) -->
    <circle cx="182.4" cy="81.6" r="5.5"/>  <!-- TF03 (155, 544) -->
    <circle cx="296.2" cy="160.0" r="5.5"/> <!-- TF10 (312, 379) -->
    <circle cx="159.9" cy="107.2" r="5.5"/> <!-- TF11 (124, 490) -->
    <circle cx="347.7" cy="148.1" r="5.5"/> <!-- TF12 (383, 404) -->
    <circle cx="247.6" cy="164.7" r="5.5"/> <!-- TF13 (245, 369) -->
    <circle cx="241.8" cy="159.0" r="5.5"/> <!-- TF15 (237, 381) -->
    <circle cx="332.4" cy="150.5" r="5.5"/> <!-- TF17 (362, 399) -->
  </g>

  <!-- Labels for Highlighted Over-Sold Farmers -->
  <g font-size="9.5" font-weight="bold" fill="#b91c1c">
    <text x="190" y="79">TF03</text>
    <text x="128" y="110">TF11</text>
    <text x="217" y="115">TF02</text>
    <text x="210" y="155">TF15</text>
    <text x="255" y="177">TF13</text>
    <text x="283" y="149">TF10</text>
    <text x="316" y="138">TF17</text>
    <text x="355" y="146">TF12</text>
  </g>
</svg>

**Observation:** If `transported_kg` and `sold_kg` described the same loads, the points would lie close to the dashed `sold = transported` line. Instead, the points are widely scattered, and **8 of the 20 farmers** sit above the diagonal line (`sold_kg > transported_kg`).

---

## Assignment 3.2 — Correlation Between `transported_kg` and `sold_kg`

- **Excel formula:** `=CORREL(D2:D21, F2:F21)`
- **Python function:** `pearsonr(data["transported_kg"], data["sold_kg"])`

| Metric | Value | Result |
| :--- | :---: | :--- |
| Pearson's $r$ | **−0.32** (`−0.3200`) | Weak negative linear association |
| $p$-value | **0.17** (`0.1690`) | **Not significant** ($p \ge 0.05$) |
| Sample size ($n$) | **20** | All 20 farmers (`TF01`–`TF20`) |

**Result:** `transported_kg` and `sold_kg` show a weak negative, statistically non-significant association ($r = -0.32$, $p = 0.17$, $n = 20$), rather than the strong positive correlation close to $+1$ expected if both columns described the same loads.

---

## Assignment 3.3 — Farmers With `sold_kg > transported_kg`

Filtering `demand_supply_data.csv` for all rows where `sold_kg > transported_kg` identifies **8 farmers** with a combined positive difference of **+1,437 kg**:

| Farmer ID | Village | Buyer Type | `transported_kg` | `sold_kg` | `sold_kg − transported_kg` (kg) |
| :--- | :--- | :--- | :---: | :---: | :---: |
| **TF02** | Benighat | Cooperative | 191 | 480 | **+289** |
| **TF03** | Dhunibesi | Collector | 155 | 544 | **+389** |
| **TF10** | Dhunibesi | Wholesaler | 312 | 379 | **+67** |
| **TF11** | Dhunibesi | Wholesaler | 124 | 490 | **+366** |
| **TF12** | Benighat | Cooperative | 383 | 404 | **+21** |
| **TF13** | Benighat | Collector | 245 | 369 | **+124** |
| **TF15** | Benighat | Wholesaler | 237 | 381 | **+144** |
| **TF17** | Dhunibesi | Collector | 362 | 399 | **+37** |
| **Total (8 farmers)** | — | — | **2,009** | **3,446** | **+1,437** |

---

## Assignment 3.4 — Buyer Comparison Table (`buyer_type` Drill-Down)

- **Excel formula:** `=SUMIF(C2:C21, "<buyer_type>", D2:D21)` and `=SUMIF(C2:C21, "<buyer_type>", F2:F21)`
- **Python code:** `data.groupby("buyer_type")[["transported_kg", "sold_kg"]].sum()`

| Buyer Type | Farmers ($n$) | `transported_kg` (kg) | `sold_kg` (kg) | Difference (`sold − transported`, kg) | Difference (%) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Wholesaler** | 11 | 5,051 | 3,783 | **−1,268** | −25.10% |
| **Collector** | 5 | 2,000 | 2,070 | **+70** | +3.50% |
| **Cooperative** | 4 | 1,480 | 1,526 | **+46** | +3.11% |
| **Total** | **20** | **8,531** | **7,379** | **−1,152** | **−13.50%** |

**Observation:** Collector (`+70 kg`, `+3.50%`) and Cooperative (`+46 kg`, `+3.11%`) totals nearly agree within 4%, whereas Wholesalers show **1,268 kg less sold than transported** (`−25.10%`), accounting for the bulk of the overall gap. Wholesaler records should be checked first.

---

## Assignment 3.5 + Recommendation 4 — Unresolved Mismatches Log (`Data_Quality.md`)

> **Integrity Rule:** All unresolved mismatches below are documented without editing or deleting any values in `demand_supply_data.csv`.

| Issue Category | Scope / Affected Records | Recorded Values & Mismatch | Status |
| :--- | :--- | :--- | :--- |
| **Total quantity gap** | All 20 farmers (`TF01`–`TF20`) | `8,531 kg` transported vs. `7,379 kg` sold (**−1,152 kg** total gap) | Unresolved — CSV unchanged |
| **Wholesaler quantity gap** | Wholesaler group ($n = 11$) | `5,051 kg` transported vs. `3,783 kg` sold (**−1,268 kg** Wholesaler gap) | Unresolved — check first |
| **Minor buyer-group gaps** | Collector ($n = 5$); Cooperative ($n = 4$) | Collector: `2,000` vs. `2,070 kg` (**+70 kg**); Cooperative: `1,480` vs. `1,526 kg` (**+46 kg**) | Unresolved — CSV unchanged |
| **Over-sold farmer rows (`sold_kg > transported_kg`)** | 8 farmers: `TF02`, `TF03`, `TF10`, `TF11`, `TF12`, `TF13`, `TF15`, `TF17` | `TF02` (+289 kg), `TF03` (+389 kg), `TF10` (+67 kg), `TF11` (+366 kg), `TF12` (+21 kg), `TF13` (+124 kg), `TF15` (+144 kg), `TF17` (+37 kg) | Unresolved — CSV unchanged |
| **Missing dates and load IDs** | All 20 rows in `demand_supply_data.csv` | No date column and no load ID column (nor trip or buyer ID linkage) are present in the table | Unresolved — data missing |

---

## Finish (Q3) + Recommendation 2 — Interpretation and File-Merge Rule

**Q3 Interpretation:** Across the 20 farmers in `demand_supply_data.csv`, `transported_kg` is not positively associated with `sold_kg` ($r = -0.32$, $p = 0.17$, $n = 20$): eight farmers record more kilograms sold than transported (`TF02`, `TF03`, `TF10`, `TF11`, `TF12`, `TF13`, `TF15`, `TF17`), and total sales fall short of total transported volume by 1,152 kg, concentrated in the Wholesaler group (−1,268 kg across $n = 11$). Because this weak, non-significant association does not establish why the quantities differ—they may reflect different trips, dates, or recording scopes rather than a single matched shipment—the two files must **not** be combined yet; before merging, verify dates, units, trips, and buyer IDs, starting with Wholesalers.

**Limitations Note (What Is Still Unknown / Missing):**
- Dates, load IDs, trip counts, and buyer IDs are missing from `demand_supply_data.csv`, so it is unknown whether the selling-price file and the transport file cover the same trips, dates, or scope.
- Because the dataset is small ($n = 20$) and consists of synthetic practice data, these findings cannot confirm real-world causes of quantity discrepancies.
