# Dhading–Kathmandu Tomato Supply Chain: Research & Analytical Report

## 1. Executive Summary & Marketing Problem

Fresh tomatoes supplied from mid-hill production pockets (Dhading, Kavrepalanchok, and Kathmandu Valley) to Kathmandu's primary wholesale hub—**Kalimati Fruits and Vegetable Market**—face four interconnected marketing challenges:

1. **Low and uneven producer price shares:** Historically, tomato farmers receive **44.61%** of the final consumer price, compared with **61.53%** for cucumber and **56.25%** for French bean (Shrestha et al., NAES).
2. **High price volatility:** Wholesale tomato prices swing sharply within a single month and across seasons due to harvest gluts, monsoon landslides, heat waves, and cross-border Indian trade.
3. **Uneven transport burdens:** Freight and marketing costs vary substantially by village distance and shipment volume, weighing heaviest on distant and small-lot farmers.
4. **Heavy post-harvest losses:** Roughly **25% to 33%** of harvested tomatoes are physically lost along the chain, with another **~20%** sold at discounted prices due to bruising and decay (Gautam et al., 2017; ANSAB/HVAP, 2011).

### Data Overview & Scope

To keep farm-gate, wholesale, and consumer figures strictly separate—and to distinguish practice data from verified market records and published research—each data source used in this report is labeled clearly below:

| Source Dataset | Data Type | Sample, Location & Period | Unit / Market Level |
| :--- | :--- | :--- | :--- |
| **Farmer Selling Price Records** | Synthetic (Practice) | 20 tomato farmers (`TF01`–`TF20`) across Dhunibesi, Benighat, Nilkantha, and Gajuri (Dhading); Nov 1–10, 2026 | Farm-gate (`NPR/kg`), Tomato Big (Nepali) |
| **Daily Wholesale Market Price Series** | Synthetic (Practice) | 30 calendar days (Nov 1–30, 2026); 28 valid trading days (Nov 3 & Nov 23 missing) | Kathmandu wholesale (`NPR/kg`), Tomato Big (Nepali) |
| **Farmer Transportation Cost Records** | Synthetic (Practice) | 20 farmers (`TF01`–`TF20`) across 4 Dhading–Kathmandu routes; 8,531 kg total | `NPR` total & `NPR/kg` (transport + other marketing) |
| **Post-Harvest Loss Records** | Synthetic (Practice) | 40 farm-to-market observations (20 farmers × 2 crop lots each); tomato, cauliflower, cabbage, bean | `kg` harvested, damaged, and marketable |
| **Kalimati Wholesale Price Snapshot** | Real Market Data | Dec 20, 2026 (Paush 5, 2083 BS); 14 vegetable varieties from `kalimatimarket.gov.np/price` | Kalimati wholesale (`NPR/kg`), min/max/avg |
| **Published Nepal Value-Chain Studies** | Historical Research | Peer-reviewed journals, NARC/NHRC releases, ANSAB/HVAP, and KFVMDB reports | Empirical surveys, field trials, and market records |

---

## 2. Supply Chain Investigation Findings

This section directly answers the core supply-chain investigation questions on farmer price shares, farm-gate prices, wholesale price volatility, transportation expenses, and post-harvest vegetable losses.

### 2.1 Producer Shares of Consumer Prices

Historical Dhading–Kathmandu value-chain research (Majimtar, Charaudi, and Malekhu to Kathmandu; Shrestha et al., NAES) recorded farmer shares of consumer prices at **44.61% for tomato** (price spread NPR 36/kg), **56.25% for French bean** (spread NPR 70/kg), and **61.53% for cucumber** (spread NPR 50/kg).

- **Why do farmers receive different shares of consumer prices?**
  1. **Perishability and spoilage risk:** Tomatoes have soft skin and high water content, producing much higher post-harvest losses (**33%** historically vs. **7%** for beans; ANSAB/HVAP, 2011). Collectors, wholesalers, and retailers build wider margins into tomatoes to absorb expected bruising and rot (Gautam et al., 2017).
  2. **Multiple intermediaries:** Multi-layered channels (farmer → collector → transporter → commission agent → wholesaler → retailer) stack handling costs and profit margins onto the final consumer price (Shrestha et al., NAES).
  3. **Minimal farm-level value addition:** Farmers generally sell ungraded produce immediately after harvest due to a lack of storage, allowing downstream traders to capture grading and repacking margins (Tiwari et al., 2020).
  4. **Market information gaps:** Smallholders in central Nepal rely primarily on fellow farmers and local traders rather than real-time wholesale bulletins, weakening farm-gate bargaining power (Pandit et al., 2020).
- **Do all tomato farmers receive about 44.61%?**
  **No.** The 44.61% benchmark is a historical average share of the *consumer* price, not a uniform payout. Comparing each farmer's farm-gate price against the same-day Kathmandu *wholesale* average (Nov 1–10, 2026, practice data) shows wide farmer-to-farmer spread: shares of wholesale prices range from **48.70%** (`TF01`, Gajuri) to **83.64%** (`TF11`, Gajuri), with a mean of **65.65%** and median of **67.04%**. Once typical retail markups (25%–35%) are added, individual farmer shares of the consumer rupee vary substantially around the historical 44.61% average.

---

### 2.2 Farm-Gate Selling Prices & Price Differences Among Farmers

#### Sorted Farmer Selling Prices (Nov 1–10, 2026 — Synthetic Practice Data)

| Rank | Farmer ID | Village | Selling Date | Buyer | Quantity (kg) | Farm-Gate Price (NPR/kg) | Same-Day Wholesale Avg (NPR/kg) | Share of Wholesale (%) |
| :---: | :---: | :--- | :---: | :--- | :---: | :---: | :---: | :---: |
| 1 | TF01 | Gajuri | 2026-11-09 | Wholesaler | 537 | **30** | 61.6 | 48.70% |
| 2 | TF15 | Dhunibesi | 2026-11-06 | Collector | 472 | **30** | 54.9 | 54.64% |
| 3 | TF05 | Dhunibesi | 2026-11-07 | Wholesaler | 536 | **32** | 57.9 | 55.27% |
| 4 | TF08 | Dhunibesi | 2026-11-07 | Collector | 219 | **32** | 57.9 | 55.27% |
| 5 | TF03 | Dhunibesi | 2026-11-08 | Cooperative | 404 | **35** | 52.0 | 67.31% |
| 6 | TF07 | Gajuri | 2026-11-04 | Collector | 271 | **35** | 59.3 | 59.02% |
| 7 | TF18 | Benighat | 2026-11-05 | Wholesaler | 323 | **35** | 53.8 | 65.06% |
| 8 | TF19 | Dhunibesi | 2026-11-05 | Collector | 343 | **35** | 53.8 | 65.06% |
| 9 | TF10 | Dhunibesi | 2026-11-05 | Collector | 593 | **38** | 53.8 | 70.63% |
| 10 | TF02 | Dhunibesi | 2026-11-06 | Wholesaler | 117 | **40** | 54.9 | 72.86% |
| 11 | TF04 | Benighat | 2026-11-05 | Wholesaler | 156 | **40** | 53.8 | 74.35% |
| 12 | TF06 | Dhunibesi | 2026-11-02 | Wholesaler | 586 | **40** | 57.1 | 70.05% |
| 13 | TF12 | Nilkantha | 2026-11-05 | Wholesaler | 260 | **40** | 53.8 | 74.35% |
| 14 | TF13 | Nilkantha | 2026-11-04 | Wholesaler | 189 | **40** | 59.3 | 67.45% |
| 15 | TF14 | Benighat | 2026-11-10 | Wholesaler | 460 | **40** | 67.4 | 59.35% |
| 16 | TF17 | Nilkantha | 2026-11-10 | Cooperative | 368 | **40** | 67.4 | 59.35% |
| 17 | TF20 | Benighat | 2026-11-04 | Collector | 372 | **40** | 59.3 | 67.45% |
| 18 | TF09 | Dhunibesi | 2026-11-01 | Collector | 554 | **42** | 55.0 | 76.36% |
| 19 | TF11 | Gajuri | 2026-11-05 | Wholesaler | 490 | **45** | 53.8 | 83.64% |
| 20 | TF16 | Nilkantha | 2026-11-10 | Wholesaler | 129 | **45** | 67.4 | 66.77% |
| **Total** | **20 farmers** | **4 villages** | **Nov 1–10** | **3 buyer types** | **7,379 kg** | **Total Rev: NPR 275,342** | — | **Mean: 65.65%** |

#### Summary Statistics & Findings

| Statistic | Farm-Gate Value | Interpretation |
| :--- | :---: | :--- |
| **Mean (Unweighted)** | **NPR 37.70 / kg** | Average selling price across the 20 farmers |
| **Quantity-Weighted Mean** | **NPR 37.31 / kg** | Total revenue (NPR 275,342) ÷ total volume (7,379 kg) |
| **Median** | **NPR 40.00 / kg** | Middle selling price (50% of farmers earned NPR 40 or more) |
| **Mode** | **NPR 40.00 / kg** | Most common price, received by **8 of 20 farmers (40%)**; second most common is NPR 35/kg (4 farmers) |
| **Min / Max / Range** | **NPR 30.00 – 45.00 (Range: 15.00)** | Top-paid farmers earned **50% more per kg** than the lowest-paid farmers |
| **Q1 / Q3 / IQR** | **NPR 35.00 / 40.00 / 5.00** | Middle 50% of prices fall between NPR 35 and NPR 40/kg |
| **Sample Variance / SD** | **20.01 / NPR 4.47 / kg** | Moderate dispersion (CV = **11.87%**; Population SD = NPR 4.36/kg) |

- **What Mean, Median, and Mode show together:** Because the **Mean (NPR 37.70)** is lower than both the **Median (NPR 40.00)** and **Mode (NPR 40.00)**, farm-gate prices are **left-skewed**. Most farmers receive the standard NPR 40/kg rate, while a smaller group selling at NPR 30–32/kg pulls the overall average down by NPR 2.30/kg.
- **Differences by village and buyer:**
  - *By Village:* **Nilkantha** averaged highest (**NPR 41.25/kg**, $n=4$), followed by **Benighat** (**NPR 38.75/kg**, $n=4$), **Gajuri** (**NPR 36.67/kg**, $n=3$), and **Dhunibesi** (**NPR 36.00/kg**, $n=9$).
  - *By Buyer:* Farmers selling directly to **wholesalers** averaged highest (**NPR 38.82/kg**, $n=11$), ahead of **cooperatives** (**NPR 37.50/kg**, $n=2$) and **local collectors** (**NPR 36.00/kg**, $n=7$).
- **Are some farmers receiving unusually low prices?** Under the formal IQR rule ($\text{Q1} - 1.5 \times \text{IQR} = \mathbf{NPR\ 27.50/kg}$), there are no extreme statistical outliers. However, below one standard deviation from the mean ($\text{Mean} - 1\ \text{SD} = \mathbf{NPR\ 33.23/kg}$), **4 farmers (20%) received unusually low prices of NPR 30–32/kg**: `TF01` (Gajuri, NPR 30), `TF15` (Dhunibesi, NPR 30), `TF05` (Dhunibesi, NPR 32), and `TF08` (Dhunibesi, NPR 32). `TF01` alone sold 537 kg at NPR 30/kg on a day when Kathmandu wholesale averaged NPR 61.60/kg—capturing only 48.70% of wholesale value.

#### Real Kalimati Wholesale Benchmark (Dec 20, 2026 / Paush 5, 2083 BS — Real Market Data)

Kept strictly separate from farm-gate prices, verified Kalimati daily wholesale prices (`kalimatimarket.gov.np/price`) illustrate wide real-world pricing tiers across tomato types:

| Tomato Category (Kalimati Wholesale) | Min (NPR/kg) | Max (NPR/kg) | Avg (NPR/kg) | Intraday Spread |
| :--- | :---: | :---: | :---: | :---: |
| **Tomato Big (Indian)** | 60 | 70 | **65.00** | NPR 10 (+16.7%) |
| **Tomato Small (Tunnel)** | 35 | 52 | **43.50** | NPR 17 (+48.6%) |
| **Tomato Small (Terai)** | 30 | 45 | **35.42** | NPR 15 (+50.0%) |
| **Tomato Small (Local)** | 20 | 30 | **25.00** | NPR 10 (+50.0%) |

---

### 2.3 Price Variation & Market Stability Over Time

Based on the 30-day Kathmandu wholesale tomato series (Nov 1–30, 2026, synthetic practice data; **28 valid trading days**, with **Nov 3 and Nov 23 missing**):

| Price Series ($n = 28$ Valid Days) | Mean | Median | Min | Max | Range | Sample Var | Sample SD | Pop. SD | CV (%) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Daily Avg Price (NPR/kg)** | **65.74** | **62.65** | **52.00** | **88.60** | **36.60** | **111.89** | **10.58** | 10.39 | **16.09%** |
| **Daily Min Price (NPR/kg)** | 57.04 | 56.50 | **43.00** | 79.00 | 36.00 | 98.92 | 9.95 | 9.77 | 17.44% |
| **Daily Max Price (NPR/kg)** | 73.57 | 71.00 | 56.00 | **104.00** | 48.00 | 161.07 | 12.69 | 12.46 | 17.25% |
| **Intraday Spread (Max − Min)** | 16.54 | 15.50 | 11.00 | 26.00 | 15.00 | 17.07 | 4.13 | 4.06 | 24.99% |

```mermaid
xychart-beta
    title "Daily Kathmandu Wholesale Tomato Price - Nov 2026 (Missing Nov 3 & 23)"
    x-axis ["1","2","4","5","6","7","8","9","10","11","12","13","14","15","16","17","18","19","20","21","22","24","25","26","27","28","29","30"]
    y-axis "Avg Price (NPR/kg)" 45 --> 95
    line [55.0, 57.1, 59.3, 53.8, 54.9, 57.9, 52.0, 61.6, 67.4, 57.0, 58.6, 56.3, 65.0, 71.1, 77.1, 77.7, 81.8, 88.6, 77.1, 77.0, 75.5, 80.9, 76.6, 67.3, 59.7, 63.7, 56.6, 54.1]
```

- **How tomato prices change over time:** Prices move in three distinct waves—an early-month baseline (Nov 1–13, mean **NPR 57.58/kg**), a sharp mid-month rally (Nov 14–25, mean **NPR 77.13/kg**, peaking on Nov 19), and a rapid late-month decline (Nov 26–30, mean **NPR 60.28/kg**).
- **Highest and lowest recorded prices:** Daily average wholesale prices ranged from a low of **NPR 52.00/kg** (Nov 8) to a peak of **NPR 88.60/kg** (Nov 19). Absolute intraday extremes spanned **NPR 43.00/kg** (Nov 8 minimum) to **NPR 104.00/kg** (Nov 19 maximum).
- **How much prices vary:** Average daily prices swung by **NPR 36.60/kg** (+70.4% from trough to peak) with a standard deviation of **NPR 10.58/kg** (CV = **16.09%**). Intraday quality/lot spreads averaged **NPR 16.54/kg** (up to NPR 26.00/kg).
- **When prices fall:**
  - *Within the 30-day series:* Short dips occurred on **Nov 4–8** (59.3 → 52.0) and **Nov 10–13** (67.4 → 56.3), followed by a steep **−38.9% slide from Nov 19 to Nov 30** (88.6 → 54.1).
  - *In historical Kalimati markets:* Steep crashes occur during peak local and Terai harvest gluts (for example, June 2023 when farmers dumped ~90 tonnes outside Kalimati; *Kathmandu Post*, 18 Jun 2023) and brief mid-monsoon spoilage sell-offs (*The Himalayan Times*). Conversely, surges align with monsoon highway landslides (Sept 2024; Aug–Oct 2026) and export spikes to India (July–Aug 2023).
- **Stable or highly variable?** **Highly variable.** Nearly half of all trading days (**13 of 28 days, 46.4%**) fell outside one standard deviation of the monthly mean (**NPR 55.16–76.32/kg**): **8 unusually high days** (Nov 16–21 and Nov 24–25) and **5 unusually low days** (Nov 1, 5, 6, 8, and 30). Multi-year KFVMDB time-series analyses likewise document strong seasonality, volatility clustering, and weather-driven shocks.

---

### 2.4 Farm-to-Market Transportation Costs

Across the 20 Dhading farmers transporting **8,531 kg** to Kathmandu (synthetic practice data):

| Cost Metric | Transport Only | Other Marketing Costs | Combined Total |
| :--- | :---: | :---: | :---: |
| **Total Across 20 Farmers** | **NPR 32,510** | NPR 7,960 | **NPR 40,470** |
| **Mean per Farmer** | **NPR 1,625.50** | NPR 398.00 | **NPR 2,023.50** |
| **Median per Farmer** | **NPR 1,735.00** | NPR 335.00 | **NPR 2,135.00** |
| **Min – Max per Farmer** | NPR 650 – 3,760 | NPR 110 – 790 | NPR 790 – 4,330 |
| **Unweighted Mean Cost / kg** | **NPR 4.04 / kg** | NPR 0.95 / kg | **NPR 4.98 / kg** |
| **Median Cost / kg** | **NPR 3.98 / kg** | NPR 0.96 / kg | **NPR 5.03 / kg** |
| **Weighted Cost / kg (Total ÷ Total kg)** | **NPR 3.81 / kg** | NPR 0.93 / kg | **NPR 4.74 / kg** |
| **Min – Max Cost / kg** | **NPR 2.66 – 5.98 / kg** | NPR 0.56 – 1.20 / kg | NPR 3.36 – 7.05 / kg |

#### Village-Level Comparison & Road Distance Context

| Village (Route to Kathmandu) | Approx. Road Distance* | Farmers ($n$) | Total Qty (kg) | Total Transport (NPR) | Mean Transport / Farmer (NPR) | Mean Cost / kg (NPR) | Median Cost / kg (NPR) | Weighted Cost / kg (NPR) | Combined / kg (Weighted) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Benighat** | ~76–80 km | 4 | 1,874 | 9,680 | **2,420.00** | **5.30** | **5.15** | **5.17** | **5.99** |
| **Gajuri** | ~65–75 km | 3 | 957 | 4,490 | 1,496.67 | **4.81** | **4.76** | **4.69** | **5.46** |
| **Nilkantha** | ~85–90 km† | 4 | 1,663 | 5,820 | 1,455.00 | **3.87** | **3.70** | **3.50** | **4.58** |
| **Dhunibesi** | ~35–45 km | 9 | 4,037 | 12,520 | 1,391.11 | **3.30** | **3.30** | **3.10** | **4.07** |
| **All Villages** | **35–90 km** | **20** | **8,531** | **32,510** | **1,625.50** | **4.04** | **3.98** | **3.81** | **4.74** |

*\*Approximate Prithvi Highway distance from Kathmandu (Kalanki). †Nilkantha (Dhadingbesi) connects via Malekhu; lower unit freight in this sample reflects larger consolidated shipments such as `TF13` (692 kg at NPR 2.86/kg).*

```mermaid
xychart-beta
    title "Mean Transport Cost per kg by Village (NPR/kg)"
    x-axis ["Benighat", "Gajuri", "Nilkantha", "Dhunibesi"]
    y-axis "Transport Cost (NPR/kg)" 0 --> 6
    bar [5.30, 4.81, 3.87, 3.30]
```

#### Individual Farmer Transport Expenses (Sorted by Transport Cost/kg Descending)

| Farmer ID | Village | Qty (kg) | Transport Cost (NPR) | Other Mkt Cost (NPR) | Transport / kg (NPR) | Combined / kg (NPR) |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| **TF14** | Benighat | 244 | 1,460 | 260 | **5.98** | **7.05** |
| **TF20** | Benighat | 360 | 1,900 | 330 | **5.28** | 6.19 |
| **TF11** | Gajuri | 124 | 650 | 140 | **5.24** | 6.37 |
| **TF16** | Nilkantha | 130 | 680 | 110 | **5.23** | 6.08 |
| **TF04** | Benighat | 749 | **3,760** | 570 | 5.02 | 5.78 |
| **TF18** | Benighat | 521 | **2,560** | 380 | 4.91 | 5.64 |
| TF07 | Gajuri | 443 | 2,110 | 280 | 4.76 | 5.40 |
| TF01 | Gajuri | 390 | 1,730 | 310 | 4.44 | 5.23 |
| TF10 | Dhunibesi | 155 | 660 | 130 | 4.26 | 5.10 |
| TF17 | Nilkantha | 489 | 1,990 | 570 | 4.07 | 5.24 |
| TF03 | Dhunibesi | 254 | 990 | 270 | 3.90 | 4.96 |
| TF09 | Dhunibesi | 283 | 960 | 340 | 3.39 | 4.59 |
| TF19 | Dhunibesi | 557 | 1,860 | 610 | 3.34 | 4.43 |
| TF12 | Nilkantha | 352 | 1,170 | 320 | 3.32 | 4.23 |
| TF08 | Dhunibesi | 309 | 1,020 | 360 | 3.30 | 4.47 |
| TF06 | Dhunibesi | 426 | 1,360 | 240 | 3.19 | 3.76 |
| TF05 | Dhunibesi | 691 | 1,980 | 690 | 2.87 | 3.86 |
| TF13 | Nilkantha | 692 | 1,980 | 790 | 2.86 | 4.00 |
| TF15 | Dhunibesi | 630 | 1,740 | 750 | 2.76 | 3.95 |
| **TF02** | Dhunibesi | 732 | 1,950 | 510 | **2.66** | **3.36** |

- **Key Findings:**
  1. **Per-farmer and per-kg burden:** Transport costs average **NPR 1,625.50 per farmer** and **NPR 4.04/kg** (weighted **NPR 3.81/kg**)—roughly **10.7%** of the mean farm-gate selling price (or **13.2%** including other marketing expenses). While Kathmandu Valley farmers often report zero direct freight because traders send vehicles (Tiwari et al., 2020), hill farmers along the Dhading corridor bear significant explicit or deducted transport costs (ANSAB/HVAP, 2011).
  2. **Village differences:** Farmers in **Benighat** pay **61% more per kg** on average (**NPR 5.30/kg**) than nearby **Dhunibesi** farmers (**NPR 3.30/kg**).
  3. **Highest-cost farmers:** By **total outlay**, large distant shippers pay the most—**`TF04`** (Benighat, NPR 3,760 for 749 kg) and **`TF18`** (Benighat, NPR 2,560 for 521 kg). By **cost per kg**, distant and small-volume shippers carry the heaviest burden—**`TF14`** (Benighat, **NPR 5.98/kg**), **`TF20`** (Benighat, **NPR 5.28/kg**), **`TF11`** (Gajuri, **NPR 5.24/kg** on 124 kg), and **`TF16`** (Nilkantha, **NPR 5.23/kg** on 130 kg). Shipment size strongly affects unit cost: within Nilkantha alone, `TF13` (692 kg) paid **NPR 2.86/kg**, nearly half `TF16`'s rate.

---

### 2.5 Post-Harvest Vegetable Losses

Across 40 farm-to-market observations covering 20 farmers (2 lots each, synthetic practice data), compared alongside historical ANSAB/HVAP (2011) benchmarks:

| Vegetable | Lots ($n$) | Harvested (kg) | Damaged (kg) | Marketable (kg) | Weighted Loss (%) | Mean Lot Loss (%) | Median (%) | SD (%) | Min – Max (%) | Historical Loss (ANSAB/HVAP 2011) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Tomato** | 8 | 7,716 | **2,325** | 5,391 | **30.13%** | **30.26%** | 29.48% | 3.36% | 26.67% – 36.56% | **33%** |
| **Cabbage** | 9 | 6,279 | 766 | 5,513 | **12.20%** | 10.52% | 10.34% | 4.13% | 5.79% – 15.35% | **13%** |
| **Cauliflower** | 11 | 11,668 | 1,274 | 10,394 | **10.92%** | 11.13% | 11.58% | 4.27% | 2.45% – 18.76% | **14%** |
| **Bean** | 12 | 8,867 | 619 | 8,248 | **6.98%** | 6.57% | 6.91% | 4.76% | 0.00% – 12.53% | **7%** |
| **All Crops** | **40** | **34,530** | **4,984** | **29,546** | **14.43%** | **13.45%** | **11.47%** | **9.62%** | **0.00% – 36.56%** | *(Green pea: 10%)* |

```mermaid
xychart-beta
    title "Mean Post-Harvest Loss (%) by Vegetable - Farm to Market"
    x-axis ["Tomato", "Cauliflower", "Cabbage", "Bean"]
    y-axis "Loss Percentage (%)" 0 --> 35
    bar [30.26, 11.13, 10.52, 6.57]
```

#### Tomato Post-Harvest Losses by Farmer Lot ($n = 8$)

| Farmer ID | Village | Harvested (kg) | Damaged (kg) | Marketable (kg) | Loss (%) |
| :---: | :--- | :---: | :---: | :---: | :---: |
| **TF04** | Benighat | 1,157 | **423** | 734 | **36.56%** |
| **TF07** | Gajuri | 820 | 266 | 554 | **32.44%** |
| **TF16** | Nilkantha | 593 | 192 | 401 | **32.38%** |
| **TF19** | Dhunibesi | 1,187 | 359 | 828 | **30.24%** |
| **TF13** | Nilkantha | 658 | 189 | 469 | **28.72%** |
| **TF18** (lot 1) | Benighat | 772 | 213 | 559 | **27.59%** |
| **TF02** | Dhunibesi | 1,074 | 295 | 779 | **27.47%** |
| **TF18** (lot 2) | Benighat | 1,455 | 388 | 1,067 | **26.67%** |

- **Key Findings:**
  1. **Kilograms damaged & percentage lost:** Out of **34,530 kg** harvested across all four crops, **4,984 kg (14.43%)** were damaged. **Tomatoes accounted for 2,325 kg (46.6% of all damaged weight)** despite representing only 22.3% of total harvested volume—suffering **30.13%** loss (nearly 3× cabbage/cauliflower and over 4× beans), closely matching the historical ANSAB/HVAP (2011) benchmark of **33%**.
  2. **Which farmers suffer highest losses:** Crop choice dominates. Every single one of the **top 6 highest-loss farmers** grew tomatoes: **`TF18`** (Benighat, tomato + tomato: **26.99%**, 601 kg lost), **`TF04`** (Benighat, tomato + cabbage: **24.70%**, 590 kg lost, including the worst individual lot at **36.56%**), **`TF02`** (Dhunibesi: **22.93%**), **`TF19`** (Dhunibesi: **21.98%**), **`TF16`** (Nilkantha: **18.27%**), and **`TF07`** (Gajuri: **15.22%**). By contrast, farmers growing hardier crops had the lowest losses (**`TF11`**: 2.92%; **`TF06`**: 4.26%; **`TF09`**: 4.36%), with three bean lots recording **0.00%** loss.
  3. **Variation across farmers:** Across all 40 crop lots, losses span **0.00% to 36.56%** (SD = 9.62%); across the 20 farmers' combined harvests, they span **2.92% to 26.99%**. Within tomatoes alone, losses vary across a narrower band of **26.67% to 36.56%** (SD = 3.36%)—meaning *every* tomato farmer lost more than one-quarter of their harvest, confirming a systemic chain problem rather than isolated individual error.

---

## 3. Closing Previously Lacking Knowledge Gaps

The baseline tomato loss report identified several critical information gaps—including a missing supply-chain flow diagram, unknown stage-wise loss splits, arrival damage by district and season, packaging cost-effectiveness, wholesaler willingness to pay for grading, mid-hill variety shelf-life trials, and transport handling impacts. Peer-reviewed studies and Kalimati market data address each gap below.

### 3.1 Complete Farm-to-Consumer Supply Chain Path

Synthesizing Shrestha et al. (NAES), Gautam et al. (2017), and Tiwari et al. (2020), the standard path from Dhading/mid-hill farms to Kathmandu consumers is:

```mermaid
flowchart LR
    A["Farmer (Dhading / Kavre / Valley)<br/>Harvest & pack in doko/crates<br/>Loss: 2% weight"] --> B["Local Collector / Cooperative<br/>Farm-gate pickup & vehicle loading<br/>Loss: 8% weight (collection + transit)"]
    B --> C["Highway Transport (Prithvi / Araniko)<br/>Mixed cargo, ambient heat, rough roads<br/>Freight: NPR 2.66–5.98/kg"]
    C --> D["Kalimati / Balkhu Wholesale<br/>Commission agents & wholesalers<br/>Loss: 9% weight (12% revenue)"]
    D --> E["Retailers / Street Vendors<br/>Sorting, display, ambient storage<br/>Loss: 6% weight (highest microbial load)"]
    E --> F["Kathmandu Consumers<br/>Total physical loss: 25%<br/>Quality-discounted: ~20%"]
```

---

### 3.2 Stage-by-Stage Split of Whole-Chain Losses (Farm-to-Market vs. Wholesale & Retail)

**Gautam, Acedo, Schreinemachers, and Subedi (2017)** (*British Food Journal*, 119(12): 2547–2558) quantified exact physical weight losses across all four stages of Nepal's tomato value chain:

| Supply Chain Stage | Segment | Physical Weight Loss (%) | Share of Total Loss | Financial Impact |
| :--- | :--- | :---: | :---: | :--- |
| **Farmers (Producers)** | Upstream (Farm-to-Market) | **2%** | 8% | ~**4%** of gross revenue |
| **Collectors (Collection & Transit)** | Upstream (Farm-to-Market) | **8%** | 32% | Reflected in shrinkage & lower bids |
| **Subtotal: Farm to Wholesale Gate** | **Upstream Total** | **10%** | **40% of total loss** | Aligns with Tiwari et al. (2020) valley estimate (~10%) |
| **Wholesalers (Market Level)** | Downstream (Market & Retail) | **9%** | 36% | ~**12%** of gross revenue *(highest relative loss)* |
| **Retailers** | Downstream (Market & Retail) | **6%** | 24% | Highest bacterial/mould load (Khadka et al., 2017) |
| **Subtotal: Wholesale & Retail** | **Downstream Total** | **15%** | **60% of total loss** | Plus ~**20%** of traded weight sold at price discounts |
| **Total Whole-Chain Loss** | **Farm to Consumer** | **25%** | **100%** | **25% weight lost + ~20% quality-discounted** |

**Key takeaway:** **40% of physical loss (10 percentage points)** occurs between harvest and arrival at wholesale, while **60% (15 percentage points)** occurs at wholesale (9%) and retail (6%). Crucially, much of the downstream spoilage is delayed breakdown caused by upstream mechanical bruising during picking, packing, and rough transit.

---

### 3.3 Arrival Damage at Kalimati by District and Season

While KFVMDB does not publish daily arrival-damage audits by district, empirical studies and market records establish clear geographic and seasonal patterns:

- **By District & Corridor Distance:**
  - *Kathmandu Valley peri-urban farms (short haul):* ~**10%** estimated farm-to-market loss (transport 4%, harvest 2%, packaging 2%, storage 2%; Tiwari et al., 2020).
  - *Mid-hill routes (~70–90 km, e.g., Dhading / Kavre / Pokhara):* Devkota et al. (2014, cited in Tiwari et al., 2020) recorded **16% overall transport loss** over a 73 km trip (**5.3%** mature-green, **19.3%** pink, **24.0%** fully red). Longer and rougher hill corridors reach **30%–33%** cumulative loss (ANSAB/HVAP, 2011; practice sample mean 30.13%).
  - *Long-distance routes (~200 km, e.g., Kavre → Chitwan):* Full-ripe fruit in unlined crates experiences severe bruising, compression, and moisture loss (Gautam et al., 2017, *Acta Horticulturae* 1179).
- **By Season:**
  - *Monsoon & Hot Summer (June–September):* **Peak arrival damage.** High heat and humidity accelerate fungal and bacterial rot (Khadka et al., 2017), while landslides along Prithvi and Araniko Highways strand trucks. During the Sept 2024 floods, total Kalimati arrivals fell from 700–800 tonnes/day to **156 tonnes/day** (*Kathmandu Post*, 30 Sep 2024); during June 2025 heatwaves, large tomato arrivals fell **36%** in a single month (*Kathmandu Post*, 5 Jun 2025).
  - *Cool Dry Winter (November–February):* **Lower physical transit rot** as ambient temperatures approach the 10–15°C optimum and roads remain open, though seasonal peak gluts trigger sharp economic losses and rejections.

---

### 3.4 Packaging Cost-Effectiveness on Nepali Roads

Evidence from **Gautam et al. (2017, *Acta Horticulturae* 1179)** (~200 km Kavre–Chitwan Srijana transport trials), **Khadka et al. (2017)**, and **APO / USAID Feed the Future** South Asian assessments compares all major container options:

| Packaging Method | Verified Loss-Reduction Performance | Economic Cost-Benefit on Nepali Roads |
| :--- | :--- | :--- |
| **Bamboo *Doko* / Sacks** | Worst performance: up to **~30%** transit/handling loss from bottom crushing and bamboo skin abrasion (USAID, 2021; APO). | Lowest cash outlay, but **highest hidden revenue loss per trip**. |
| **Ordinary Unlined Plastic Crates (RPCs)** | Eliminates heavy bottom-stack crushing vs. *doko* (South Asian RPC transitions cut losses from ~30% toward ~5%–10%; APO; cuts mould ~30% with washing/grading, Khadka et al., 2017), **but produced the highest wall-friction bruising among crate treatments** on bumpy Nepali roads (Gautam et al., 2017). | Reusable across dozens to hundreds of trips (very low amortized cost per trip), but **should be lined** for hill highways. |
| **Newspaper- or Plastic-Lined Ventilated Crates** | **Significantly reduced mechanical bruising and wall friction** compared to unlined crates during long-distance Nepali transit (Gautam et al., 2017). | **Highest loss reduction per rupee** for short-to-medium Dhading/Kavre → Kalimati routes (reusable crate + negligible per-trip liner cost). |
| **50 µm LDPE Perforated Bags (MAP) Inside Crates** | Achieved the **lowest absolute transport damage and physiological weight loss** in Nepali trials; 25–50 µm film preserved firmness and extended shelf life (Gautam et al., 2017). | Adds recurring bag expense per shipment; best return on **long-haul (>100–200 km)** or **hot/monsoon** shipments harvested at breaker stage. |
| **Shallow Stackable Trays** | Eliminates vertical compression weight on lower layers, protecting riper fruit. | Slightly higher transport volume cost per kg; best reserved for high-value tunnel tomatoes targeting hotels and supermarkets. |

---

### 3.5 Will Kalimati Wholesalers Pay More for Graded Fruit?

**Yes—Kalimati wholesale pricing already pays substantial premiums for size, uniformity, and cleanliness, while heavily discounting unsorted or bruised lots.**

1. **Direct Evidence from Real Kalimati Prices (Dec 20, 2026):** Wholesale prices vary sharply across categories—**Tomato Big (Indian)** averaged **NPR 65.00/kg** (2.60× **Tomato Small Local** at NPR 25.00/kg), and **Tomato Small (Tunnel)** averaged **NPR 43.50/kg** (+74% over open-field Local). Even *within the exact same category* (`Tomato Small Tunnel`), the daily floor-to-ceiling spread was **NPR 17/kg** (NPR 35 min to NPR 52 max — a **+48.6% premium** for top-grade lots).
2. **Strong Wholesaler Financial Incentive:** Wholesalers lose **12% of gross revenue** to spoilage—triple the farmers' relative revenue loss (4%)—and roughly **20% of traded tomatoes** are sold at quality discounts (Gautam et al., 2017). Buyers serving hotels, restaurants, and supermarkets pay toward the daily maximum rate for clean, uniform, breaker-stage, crate-packed Grade-A fruit, while slashing bids on mixed lots to offset spoilage risk.
3. **Why Farmers Often See "One Flat Price":** In Tiwari et al. (2020), none of the 60 surveyed farmers graded because farm-gate collectors bought ungraded loads at one flat price, then sorted and repacked downstream to capture the grade premium themselves. Farmers only capture grading premiums when selling **pre-graded lots through cooperatives or direct grade-linked agreements with Kalimati commission agents**.

---

### 3.6 Mid-Hill vs. Terai Tomato Varieties & Shelf-Life Trials

While AVRDC long-shelf-life lines tested by Rawal et al. (2017) (lasting 8–10 days longer than local checks) were trialed in the Terai, **NARC's National Horticulture Research Center (NHRC) in Khumaltar (Lalitpur, mid-hills)** has bred and released commercial hybrids specifically for Kathmandu's mid-hill supply pockets (Kavre, Dhading, Lalitpur):

- **Srijana (F1 hybrid, NARC/HRD Khumaltar, released 2010; `HRD-1 × HRD-17`):** Widely adopted across Kavre and Dhading plastic tunnels; delivers **50–100+ t/ha** under tunnel management, resists bacterial wilt and late blight, and averages **~15 days ambient shelf life** under normal control conditions—extendable to **21–30+ days** using $\text{CaCl}_2$ treatments, LDPE perforated packaging, or CoolBot storage.
- **Khumal Hybrid-2 (`HRA14 × HRD7`) & Khumal Hybrid-3 (`HRA20 × HRD2`):** Released by NARC and the National Seed Board in **2021** for mid-hill plastic-tunnel and open-field production. Both were selected for disease resistance, thicker pericarp, firmer texture, and improved transportability/shelf life relative to traditional open-pollinated varieties.

---

### 3.7 Transport Loading, Vehicle Conditions & Cool-Hour Transit

Transport accounts for **4% of farm-to-market loss** in Kathmandu Valley (the single largest stage; Tiwari et al., 2020) and **8% weight loss** at the collector/transit node nationally (Gautam et al., 2017). Unbalanced stacking, mixed heavy cargo, and daytime ambient heat drive both immediate crushing and delayed rot. Because ripe tomatoes keep best at **10–15°C and 85–95% relative humidity**, shifting dispatches to **cool nighttime/early-morning hours** and using rigid, lined, evenly stacked crates provides immediate, low-cost loss reduction.

---

## 4. Data Limitations & Analytical Cautions

1. **Practice vs. Real Data:** The four farmer-level and 30-day datasets are **synthetic practice datasets** designed to model Dhading–Kathmandu conditions; they should not be cited as live field surveys. Only the Dec 20, 2026 Kalimati wholesale snapshot and published studies represent empirical real-world measurements.
2. **Missing Trading Days:** Two dates (`2026-11-03` and `2026-11-23`) are missing from the 30-day wholesale price series; all volatility metrics reflect the 28 valid days.
3. **Small Sample Size:** A sample of 20 farmers (with 3–9 farmers per village and 8 tomato loss lots) describes only those sampled farmers and cannot be generalized statistically across all of Dhading without larger random sampling.
4. **Descriptive Patterns Do Not Prove Causation:** Observed associations—such as lower average prices from collectors vs. wholesalers (NPR 36.00 vs. NPR 38.82/kg) or lower unit freight in Nilkantha vs. Gajuri—reflect combined effects of selling dates, shipment sizes, and buyer relationships rather than single-factor causation.
5. **Single-Day Market Snapshot:** The real Kalimati snapshot reflects a single winter day (Paush 5, 2083 BS) and does not capture monsoon disruptions or summer harvest gluts.

---

## 5. Practical Recommendations

| Priority | Action | Supporting Evidence | Expected Benefit |
| :---: | :--- | :--- | :--- |
| **1** | **Pick at breaker stage & pack in lined ventilated plastic crates** | 5.3% mature-green vs. 24% red transport loss (Devkota et al., 2014); lined crates & 50 µm perforated bags cut transit bruising sharply (Gautam et al., 2017) | Directly reduces both the 10% upstream loss and latent bruising driving the 15% downstream loss |
| **2** | **Consolidate small loads through village cooperatives** | Small shipments (124–155 kg) paid NPR 4.26–5.24/kg vs. large loads (630–732 kg) at NPR 2.66–2.87/kg | Lowers unit freight costs by **30%–45%** for Benighat, Gajuri, and Nilkantha smallholders |
| **3** | **Share daily Kalimati prices at local collection centers** | 20% of sampled farmers sold at NPR 30–32/kg (down to 48.7% of wholesale); central Nepal farmers lack real-time price info (Pandit et al., 2020) | Narrows farm-gate price gaps and strengthens farmer bargaining power |
| **4** | **Introduce cooperative pre-grading with grade-based wholesale deals** | Real Kalimati data shows a +48.6% intraday price spread within Tunnel tomatoes; wholesalers lose 12% of gross revenue to spoilage | Shifts grade-A price premiums from middlemen back to farmers |
| **5** | **Establish small shaded/evaporative cool rooms near collection hubs** | Large cold stores in Banepa and Benighat remain closed; cool storage extends Srijana shelf life from ~15 to 21–30+ days | Protects farmers during 3–7 day monsoon highway closures and short-term market gluts |

---

## 6. References

1. **Gautam, S., Acedo, A. L., Schreinemachers, P., & Subedi, B. P. (2017).** *Volume and value of postharvest losses: the case of tomatoes in Nepal.* **British Food Journal**, 119(12), 2547–2558. DOI: `https://doi.org/10.1108/BFJ-12-2016-0632`
2. **Shrestha, R., Kattel, R. R., Dutta, J. P., & Dhakal, S. C.** *Price Spread of Vegetable from Farmgate to Consumers: Case Study from Dhading to Kathmandu Market in Nepal.* In *Proceedings of the Fifth International Agricultural Marketing Conference on "Marketing and Value Chain Development in Agriculture"*, Nepal Agricultural Economics Society (NAES) & Agribusiness Promotion and Marketing Development Directorate, Kathmandu, p. 272.
3. **ANSAB / High Value Agriculture Project (HVAP) (2011).** *Off-season Vegetable Value Chain Analysis in the HVAP Districts.* Asia Network for Sustainable Agriculture and Bioresources (ANSAB), Kathmandu (`https://ansab.org.np`).
4. **Pandit, S. S., Kuwornu, J. K. M., Datta, A., Yaseen, M., & Anal, A. K. (2020).** *Analysis of marketing information sources among smallholder vegetable farmers.* **International Journal of Vegetable Science** (Taylor & Francis).
5. **Tiwari, I., Shah, K. K., Tripathi, S., Modi, B., Subedi, S., & Shrestha, J. (2020).** *Post-harvest practices and loss assessment in tomato in Kathmandu, Nepal.* **Journal of Agriculture and Natural Resources**, 3(2), 335–352 (including citation of Devkota et al., 2014).
6. **Gautam, D. M., Tripathi, K. M., Acedo, A. L., et al. (2017).** *Effect of maturity stage and packaging method used in transportation on reduction of transportation loss and extension of shelf-life in tomato* & *Plastic film packaging of breaker-stage tomato.* **Acta Horticulturae**, 1179, pp. 201–206 & 223–228.
7. **Khadka, R. B., Marasini, M., Rawal, R., Gautam, D. M., & Acedo, A. L. (2017).** *Effects of variety and postharvest handling practices on microbial population at different stages of the value chain of fresh tomato in western Terai of Nepal.* **BioMed Research International**.
8. **Rawal, R., Gautam, D. M., et al. (2017).** *Evaluation of AVRDC advanced lines of long-shelf-life tomato in the Terai region of Nepal.*
9. **Nepal Agricultural Research Council (NARC) / National Horticulture Research Center (NHRC), Khumaltar & National Seed Board (2010, 2021).** Official varietal release records and post-harvest shelf-life evaluations for **Srijana** (2010), **Khumal Hybrid-2** (2021), and **Khumal Hybrid-3** (2021).
10. **Kalimati Fruits and Vegetable Market Development Board (KFVMDB).** *Daily Wholesale Price Bulletin — Dec 20, 2026 (Paush 5, 2083 BS)*, `https://kalimatimarket.gov.np/price`.
11. **Asian Productivity Organization (APO) & USAID Feed the Future Innovation Lab for Horticulture (2021).** Postharvest loss and reusable plastic crate assessments for South Asian and Nepalese vegetable supply chains.
12. **National Market & News Reports:** *Kathmandu Post* (18 Jun 2023; 7 Aug 2023; 30 Sep 2024; 5 Jun 2025; Aug–Oct 2026) and *The Himalayan Times* (monsoon vegetable spoilage and price volatility reports).
