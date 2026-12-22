# Data Quality Log — `demand_supply_data.csv`

**Audit Reference:** Assignment 3.5 + Recommendation 4 (Member 3 Consistency Audit)  
**Source File Checked:** `demand_supply_data.csv` ($n = 20$ rows, 6 columns; synthetic practice data)  
**Integrity Rule:** Every unresolved mismatch is documented below without editing, overwriting, or deleting any values in `demand_supply_data.csv`.

---

## 1. Summary of Unresolved Mismatches

| Log ID | Issue | Scope | Verified Values | Action Required |
| :--- | :--- | :--- | :--- | :--- |
| **DQ-01** | **Total quantity gap** | All 20 farmers (`TF01`–`TF20`) | `8,531 kg` transported vs. `7,379 kg` sold (**−1,152 kg** gap; −13.50%) | Hold file merge until reconciled |
| **DQ-02** | **Wholesaler quantity gap** | `buyer_type = Wholesaler` ($n = 11$) | `5,051 kg` transported vs. `3,783 kg` sold (**−1,268 kg** gap; −25.10%) | Priority audit: verify Wholesaler records first |
| **DQ-03** | **Collector & Cooperative gaps** | `Collector` ($n = 5$); `Cooperative` ($n = 4$) | Collector: `2,000` vs. `2,070 kg` (**+70 kg**); Cooperative: `1,480` vs. `1,526 kg` (**+46 kg**) | Verify individual row alignment (group totals mask row-level over-sales) |
| **DQ-04** | **8 over-sold rows (`sold_kg > transported_kg`)** | `TF02`, `TF03`, `TF10`, `TF11`, `TF12`, `TF13`, `TF15`, `TF17` | Combined excess of **+1,437 kg** across 8 farmers (detailed in Section 2) | Verify whether sales include multiple trips or separate dates |
| **DQ-05** | **Missing dates and load IDs** | All 20 rows | No `date` column and no `load_id` column (plus no trip count or buyer ID key) | Collect `load_id` and `date` before joining files |

---

## 2. Detailed Log of All 8 Over-Sold Rows (`sold_kg > transported_kg`)

| Farmer ID | Village | Buyer Type | `transported_kg` | `sold_kg` | `sold_kg − transported_kg` (kg) | Status |
| :--- | :--- | :--- | :---: | :---: | :---: | :--- |
| `TF02` | Benighat | Cooperative | 191 | 480 | **+289** | Unresolved — original CSV value preserved |
| `TF03` | Dhunibesi | Collector | 155 | 544 | **+389** | Unresolved — original CSV value preserved |
| `TF10` | Dhunibesi | Wholesaler | 312 | 379 | **+67** | Unresolved — original CSV value preserved |
| `TF11` | Dhunibesi | Wholesaler | 124 | 490 | **+366** | Unresolved — original CSV value preserved |
| `TF12` | Benighat | Cooperative | 383 | 404 | **+21** | Unresolved — original CSV value preserved |
| `TF13` | Benighat | Collector | 245 | 369 | **+124** | Unresolved — original CSV value preserved |
| `TF15` | Benighat | Wholesaler | 237 | 381 | **+144** | Unresolved — original CSV value preserved |
| `TF17` | Dhunibesi | Collector | 362 | 399 | **+37** | Unresolved — original CSV value preserved |

---

## 3. File-Merge Status (Recommendation 2)

- **Merge Decision:** **Do not combine** the selling-price and transport files yet.
- **Verification Sequence:** Confirm **dates**, **units**, **trips**, and **buyer IDs**, starting with **Wholesalers** (`−1,268 kg` gap).
