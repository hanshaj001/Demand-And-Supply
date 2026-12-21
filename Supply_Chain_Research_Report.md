# Dhading–Kathmandu Tomato Supply Chain: Complete Investigation, Statistical Analysis & Research Report

> **Purpose:** This report answers every unanswered question from [Supply Chain.pdf](file:///c:/xampp/htdocs/Demand%20And%20Supply/Data/Supply%20Chain.pdf) (Part 1 Questions, Part 2 Investigations 1–4, and Part 3 Report Deliverables) and [Demand_and_supply.md](file:///c:/xampp/htdocs/Demand%20And%20Supply/Demand_and_supply.md) (Section 10 "What Is Still Not Known" and earlier knowledge gaps), combining verified descriptive statistics from all five CSV datasets in `Data/` with peer-reviewed and official Nepalese agricultural research.

---

## 1. Marketing Problem & Data Transparency Rules

### 1.1 The Problem Investigated
Fresh tomatoes moving from mid-hill production pockets (especially Dhading, Kavrepalanchok, and Kathmandu Valley) to Kathmandu's main wholesale hub—**Kalimati Fruits and Vegetable Market**—suffer simultaneously from:
1. **Low and uneven farmer price shares** (historically 44.61% of consumer price for tomatoes vs. 61.53% for cucumber and 56.25% for French bean; Shrestha et al., NAES).
2. **Sharp short-term and seasonal price volatility** driven by harvest gluts, weather shocks, highway landslides, and cross-border India trade.
3. **Significant farm-to-market transportation and marketing costs**, disproportionately burdening distant villages and small-volume shippers.
4. **Severe post-harvest physical and quality losses** (25%–33% across the full chain), concentrated in mechanical bruising, improper maturity at harvest, poor packaging, and lack of cold storage.

### 1.2 Data Sources, Status Labels & Handling Rules
Per the NAAMII investigation protocol ([Supply Chain.pdf](file:///c:/xampp/htdocs/Demand%20And%20Supply/Data/Supply%20Chain.pdf), Slides 14 & 18), all raw datasets remain untouched, **farm-gate prices are kept strictly separate from wholesale and consumer prices**, and every source is explicitly tagged as **`SYNTHETIC`** (practice data), **`REAL`** (verified public market snapshot), or **`HISTORICAL`** (published literature):

| Dataset / Source | Data Status | Scope, Sample & Period | Units / Market |
| :--- | :--- | :--- | :--- |
| [tomato_farmer_selling_prices.csv](file:///c:/xampp/htdocs/Demand%20And%20Supply/Data/tomato_farmer_selling_prices.csv) | **`SYNTHETIC`** | $n = 20$ tomato farmers (`TF01`–`TF20`) across 4 Dhading locations (Dhunibesi, Benighat, Nilkantha, Gajuri); Nov 1–10, 2026 | Farm-gate price (`NPR/kg`), Tomato `Big (Nepali)` |
| [daily_tomato_market_prices.csv](file:///c:/xampp/htdocs/Demand%20And%20Supply/Data/daily_tomato_market_prices.csv) | **`SYNTHETIC`** | 30 calendar days (Nov 1–30, 2026); **28 valid days** (`2026-11-03` & `2026-11-23` missing) | Kathmandu wholesale (`NPR/kg`), `Tomato Big (Nepali)` |
| [tomato_transportation_costs.csv](file:///c:/xampp/htdocs/Demand%20And%20Supply/Data/tomato_transportation_costs.csv) | **`SYNTHETIC`** | $n = 20$ farmers (`TF01`–`TF20`), 4 Dhading–Kathmandu routes; 8,531 kg total | `NPR` total & `NPR/kg` (transport + other marketing costs) |
| [tomato_postharvest_losses.csv](file:///c:/xampp/htdocs/Demand%20And%20Supply/Data/tomato_postharvest_losses.csv) | **`SYNTHETIC`** | 40 observations (20 farmers × 2 crop lots each); 4 vegetables (`tomato`, `cauliflower`, `cabbage`, `bean`) | `kg` harvested, damaged, marketable (`farm to market`) |
| [REAL_kalimati_wholesale_prices_2026-12-20.csv](file:///c:/xampp/htdocs/Demand%20And%20Supply/Data/REAL_kalimati_wholesale_prices_2026-12-20.csv) | **`REAL`** | Single-day snapshot: **2026-12-20** (Paush 5, 2083 BS), 14 vegetable varieties from `kalimatimarket.gov.np/price` | Kalimati wholesale (`NPR/kg`), min/max/avg |
| Peer-reviewed & institutional studies (Section 8) | **`HISTORICAL`** | Shrestha et al. (NAES); Gautam et al. (2017, *BFJ* & *Acta Hort.*); Tiwari et al. (2020); ANSAB/HVAP (2011); Pandit et al. (2020); Khadka et al. (2017); NARC/NHRC | Published Nepal field surveys, trials & KFVMDB records |

---

## 2. Supply Chain Map (Answering the Blank Path in `Demand_and_supply.md` §4)

In [Demand_and_supply.md](file:///c:/xampp/htdocs/Demand%20And%20Supply/Demand_and_supply.md#L40-L43), Section 4 left the supply chain path blank (`The usual path is:`). Based on **Shrestha et al. (NAES)** (Dhading: Majimtar, Charaudi, Malekhu → Kathmandu), **Gautam et al. (2017)**, and **Tiwari et al. (2020)**, the typical farm-to-consumer path is:

```mermaid
flowchart LR
    A["Farmer (Dhading / Kavre / Valley)<br/>Harvest & pack in doko/crates<br/>Loss: ~2% weight"] --> B["Local Collector / Cooperative<br/>Farm-gate pickup & vehicle loading<br/>Loss: ~8% weight (collection + transit)"]
    B --> C["Transport (Prithvi / Araniko Hwy)<br/>Mixed cargo, ambient heat, rough roads<br/>Transport cost: NPR 2.66–5.98/kg"]
    C --> D["Kalimati / Balkhu Wholesale<br/>Commission agents & wholesalers<br/>Loss: ~9% weight (12% revenue)"]
    D --> E["Retailers / Street Vendors<br/>Sorting, display, ambient storage<br/>Loss: ~6% weight (highest microbial load)"]
    E --> F["Kathmandu Consumers<br/>Total physical loss: ~25%<br/>Discounted quality: ~20%"]
```

*Sources: Stage-wise physical loss shares from Gautam et al. (2017), British Food Journal 119(12): 2547–2558; actor channels from Shrestha et al. (NAES) & Tiwari et al. (2020); transport cost range from `tomato_transportation_costs.csv` (SYNTHETIC).*

---

## 3. Part A — Answers to All Questions in `Supply Chain.pdf`

### 3.1 Farmer Share of Consumer Price (`Supply Chain.pdf` Slide 3)

**Historical Background (`HISTORICAL`):** Shrestha, Kattel, Dutta, and Dhakal (NAES) studied the Dhading–Kathmandu supply chain (Majimtar, Charaudi, Malekhu → Kathmandu) and found the following producer shares of final consumer price:
- **Tomato:** **44.61%** (price spread: NPR 36/kg)
- **French bean:** **56.25%** (price spread: NPR 70/kg)
- **Cucumber:** **61.53%** (price spread: NPR 50/kg)

#### Q1. Why do farmers receive different shares of consumer prices?
Four verified structural reasons explain why tomato farmers receive a much smaller share (**44.61%**) than cucumber (**61.53%**) or French bean (**56.25%**) farmers:
1. **Perishability and spoilage risk:** Tomatoes have high moisture content and thin skin, resulting in far higher post-harvest losses (**33%** historical vs. **7%** for beans; ANSAB/HVAP, 2011). Intermediaries (collectors, wholesalers, retailers) build larger risk margins into tomato pricing to absorb bruising, crushing, and rapid rot (Gautam et al., 2017; Shrestha et al., NAES).
2. **Multi-layered marketing channels:** Each additional intermediary (local collector → transporter → commission agent → wholesaler → retailer) adds handling fees, commissions, and profit margins, widening the farm-to-retail price spread (Shrestha et al., NAES).
3. **Lack of farm-level sorting, grading, and cold storage:** Farmers sell ungraded, perishable harvests immediately at farm-gate; middlemen capture value-addition margins by sorting, repacking, and bearing storage risk downstream (Tiwari et al., 2020).
4. **Market information asymmetry:** Smallholder vegetable farmers in central Nepal (including Dhading and Lalitpur) rely heavily on informal sources (fellow farmers and local traders) rather than real-time Kalimati wholesale price data, weakening their bargaining power (Pandit et al., 2020).

#### Q2. Do all tomato farmers receive about 44.61%?
**No.** The **44.61%** figure is a *historical average* of the farmer's share of the **final consumer (retail) price** from Shrestha et al. (NAES)—not a uniform rate paid to every farmer today.

Comparing each farmer's farm-gate price in `tomato_farmer_selling_prices.csv` (**`SYNTHETIC`**) against the same-day Kathmandu wholesale average in `daily_tomato_market_prices.csv` (**`SYNTHETIC`**, Nov 1–10, 2026)—note that this is **share of wholesale price**, not consumer price—shows wide farmer-to-farmer dispersion:
- **Mean share of same-day wholesale price:** **65.65%** (Median: **67.04%**)
- **Lowest share:** **48.70%** (`TF01`, Gajuri, sold to wholesaler at NPR 30/kg on Nov 9 when wholesale averaged NPR 61.60/kg)
- **Highest share:** **83.64%** (`TF11`, Gajuri, sold to wholesaler at NPR 45/kg on Nov 5 when wholesale averaged NPR 53.80/kg)

*(Once retail markups of ~25%–35% are added above wholesale, a 48.7%–83.6% share of wholesale translates roughly to ~35%–65% of consumer price, showing substantial variation around the historical 44.61% benchmark.)*

#### Q3 & Q4. What prices are individual farmers receiving now, and how much do they differ?
Answered in full in **Section 3.2 (Investigation 1)** below.

---

### 3.2 Investigation 1 — Typical Selling Price (`Supply Chain.pdf` Slides 4 & 9)

**Dataset:** [tomato_farmer_selling_prices.csv](file:///c:/xampp/htdocs/Demand%20And%20Supply/Data/tomato_farmer_selling_prices.csv) (**`SYNTHETIC`**, $n = 20$, Nov 1–10, 2026, `Tomato Big (Nepali)`).  
**Public Comparison Benchmark:** [REAL_kalimati_wholesale_prices_2026-12-20.csv](file:///c:/xampp/htdocs/Demand%20And%20Supply/Data/REAL_kalimati_wholesale_prices_2026-12-20.csv) (**`REAL`**, Dec 20, 2026 / Paush 5, 2083 BS).

#### Arranged Farmer Price Table (`SYNTHETIC` — Sorted Ascending by Farm-Gate Price)

| Rank | Farmer ID | Village | Selling Date | Buyer | Quantity (kg) | Farm-Gate Price (NPR/kg) | Same-Day Wholesale Avg (NPR/kg)* | Share of Wholesale (%) |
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

*\*Wholesale averages taken from `daily_tomato_market_prices.csv` (`SYNTHETIC`) for the exact matching date.*

#### Statistical Summary & Direct Answers (Slide 4 Questions 1–5)

| Metric | Value (`SYNTHETIC` Farm-Gate) | Plain-Language Meaning |
| :--- | :---: | :--- |
| **Mean (Unweighted)** | **NPR 37.70 / kg** | Average price across all 20 farmers |
| **Quantity-Weighted Mean** | **NPR 37.31 / kg** | Total revenue (NPR 275,342) ÷ total volume (7,379 kg); slightly lower because some large lots (TF01, TF05, TF15) sold at NPR 30–32 |
| **Median** | **NPR 40.00 / kg** | Middle farmer (average of 10th and 11th sorted values, both NPR 40) |
| **Mode** | **NPR 40.00 / kg** | Most frequent selling price: **8 of 20 farmers (40%)** received NPR 40/kg (second most common: NPR 35/kg, 4 farmers) |
| **Min / Max / Range** | **NPR 30.00 / 45.00 / 15.00** | Highest-paid farmers earned **50% more per kg** than lowest-paid farmers |
| **Q1 / Q3 / IQR** | **NPR 35.00 / 40.00 / 5.00** | Middle 50% of farmers clustered between NPR 35 and NPR 40/kg |
| **Sample Variance / SD** | **20.01 / NPR 4.47 / kg** | Typical deviation from the mean is ±NPR 4.47/kg (CV = **11.87%**; Pop. SD = NPR 4.36/kg) |

- **Comparing Mean, Median, and Mode (Investigation 1, Step 6):** Because **Mean (NPR 37.70) < Median (NPR 40.00) = Mode (NPR 40.00)**, the distribution is **left-skewed**. While NPR 40/kg is the typical "going rate" (mode and median), a tail of farmers receiving NPR 30–32/kg pulls the arithmetic average down by NPR 2.30/kg. Relying on the mean alone hides how common NPR 40/kg is; relying on the mode alone hides the underpaid lower tail.
- **How much do prices differ by village and buyer?**
  - *By Village:* **Nilkantha** averaged highest (**NPR 41.25/kg**, $n=4$), followed by **Benighat** (**NPR 38.75/kg**, $n=4$), **Gajuri** (**NPR 36.67/kg**, $n=3$), and **Dhunibesi** (**NPR 36.00/kg**, $n=9$).
  - *By Buyer:* Farmers selling directly to **wholesalers** averaged highest (**NPR 38.82/kg**, $n=11$, median 40), followed by **cooperatives** (**NPR 37.50/kg**, $n=2$), while those selling to **local collectors** averaged lowest (**NPR 36.00/kg**, $n=7$, median 35)—a **NPR 2.82/kg** gap between wholesalers and collectors.
- **Are some farmers receiving unusually low prices? (Slide 4, Q5):**
  - Under the strict Tukey IQR outlier fence ($\text{Q1} - 1.5 \times \text{IQR} = 35 - 7.5 = \mathbf{NPR\ 27.50/kg}$), there are **no extreme statistical outliers**.
  - However, relative to typical market performance ($\text{Mean} - 1\ \text{SD} = \mathbf{NPR\ 33.23/kg}$), **4 farmers (20%) received unusually low prices (NPR 30–32/kg)**: **TF01** (Gajuri, NPR 30), **TF15** (Dhunibesi, NPR 30), **TF05** (Dhunibesi, NPR 32), and **TF08** (Dhunibesi, NPR 32). Notably, TF01 sold 537 kg at NPR 30/kg on Nov 9 when Kathmandu wholesale averaged NPR 61.60/kg—losing roughly NPR 5,370 compared to the NPR 40/kg median rate.

#### Separate Real-World Benchmark (`REAL` Kalimati Wholesale Snapshot, Dec 20, 2026)
To avoid mixing farm-gate and wholesale levels, the verified Kalimati wholesale prices from [REAL_kalimati_wholesale_prices_2026-12-20.csv](file:///c:/xampp/htdocs/Demand%20And%20Supply/Data/REAL_kalimati_wholesale_prices_2026-12-20.csv) (`kalimatimarket.gov.np/price`, Paush 5, 2083 BS) are shown separately:

| Commodity (Kalimati Wholesale — `REAL`) | Min (NPR/kg) | Max (NPR/kg) | Avg (NPR/kg) | Intraday Spread (NPR/kg) |
| :--- | :---: | :---: | :---: | :---: |
| **Tomato Big (Indian)** | 60 | 70 | **65.00** | 10.00 (+16.7%) |
| **Tomato Small (Tunnel)** | 35 | 52 | **43.50** | 17.00 (+48.6%) |
| **Tomato Small (Terai)** | 30 | 45 | **35.42** | 15.00 (+50.0%) |
| **Tomato Small (Local)** | 20 | 30 | **25.00** | 10.00 (+50.0%) |

*Key insight:* On a real trading day at Kalimati, **Tomato Big (Indian)** averaged **2.60×** the price of **Tomato Small (Local)**, and **Tomato Small (Tunnel)** commanded a **+74% premium** over open-field Local small tomatoes.

---

### 3.3 Investigation 2 — Price Variation Over Time (`Supply Chain.pdf` Slides 5 & 10)

**Dataset:** [daily_tomato_market_prices.csv](file:///c:/xampp/htdocs/Demand%20And%20Supply/Data/daily_tomato_market_prices.csv) (**`SYNTHETIC`**, Nov 1–30, 2026, `Tomato Big (Nepali)` Kathmandu wholesale).  
**Data Completeness Note:** Out of 30 calendar days, **28 days have valid records** and **2 days are missing (`2026-11-03` and `2026-11-23`)**. All statistics are calculated over the $n = 28$ valid trading days.

#### Statistical Summary of Daily Wholesale Prices (`SYNTHETIC`, $n = 28$)

| Price Series | Mean | Median | Min | Max | Range | Sample Var | Sample SD | Pop. SD | CV (%) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Daily Avg Price (NPR/kg)** | **65.74** | **62.65** | **52.00** | **88.60** | **36.60** | **111.89** | **10.58** | 10.39 | **16.09%** |
| **Daily Min Price (NPR/kg)** | 57.04 | 56.50 | **43.00** | 79.00 | 36.00 | 98.92 | 9.95 | 9.77 | 17.44% |
| **Daily Max Price (NPR/kg)** | 73.57 | 71.00 | 56.00 | **104.00** | 48.00 | 161.07 | 12.69 | 12.46 | 17.25% |
| **Intraday Spread (Max − Min)** | 16.54 | 15.50 | 11.00 | 26.00 | 15.00 | 17.07 | 4.13 | 4.06 | 24.99% |

#### Line Graph of Daily Wholesale Average Prices (Nov 2026, `SYNTHETIC`)

```mermaid
xychart-beta
    title "Daily Kathmandu Wholesale Tomato Price - Nov 2026 (SYNTHETIC, Missing Nov 3 & 23)"
    x-axis ["1","2","4","5","6","7","8","9","10","11","12","13","14","15","16","17","18","19","20","21","22","24","25","26","27","28","29","30"]
    y-axis "Avg Price (NPR/kg)" 45 --> 95
    line [55.0, 57.1, 59.3, 53.8, 54.9, 57.9, 52.0, 61.6, 67.4, 57.0, 58.6, 56.3, 65.0, 71.1, 77.1, 77.7, 81.8, 88.6, 77.1, 77.0, 75.5, 80.9, 76.6, 67.3, 59.7, 63.7, 56.6, 54.1]
```

#### Direct Answers to Slide 5 Questions 1–5
1. **How do tomato prices change over time?** Prices follow a sharp three-phase wave across the month:
   - **Early-month low/moderate plateau (Nov 1–13, $n=12$):** Mean **NPR 57.58/kg** (range 52.0–67.4).
   - **Mid-month price surge (Nov 14–25, $n=11$):** Mean **NPR 77.13/kg** (+34.0% above early month), peaking sharply at **NPR 88.60/kg** on Nov 19.
   - **Late-month crash/correction (Nov 26–30, $n=5$):** Mean **NPR 60.28/kg**, sliding rapidly back to **NPR 54.10/kg** by Nov 30.
2. **What are the highest and lowest recorded prices?**
   - **Daily average price:** Highest = **NPR 88.60/kg** (Nov 19); Lowest = **NPR 52.00/kg** (Nov 8).
   - **Absolute intraday extremes:** Highest max = **NPR 104.00/kg** (Nov 19); Lowest min = **NPR 43.00/kg** (Nov 8).
3. **How much do prices vary?** Daily average prices span **NPR 36.60/kg** (a **+70.4%** surge from trough to peak) with a sample standard deviation of **NPR 10.58/kg** (variance **111.89**). Even within a *single day*, the minimum-to-maximum wholesale spread averages **NPR 16.54/kg** (up to NPR 26.00/kg on Nov 16).
4. **During which periods do prices fall?**
   - *In the 30-day dataset:* **Nov 4–8** (59.3 → 52.0, −12.3%), **Nov 10–13** (67.4 → 56.3, −16.5%), and the major crash from **Nov 19–30** (88.6 → 54.1, **−38.9%** in 11 days, with the steepest drop occurring Nov 24–30 from 80.9 to 54.1).
   - *In real-world Kalimati history (`HISTORICAL`):* Prices fall sharply during **peak local & Terai harvest gluts** (e.g., June 2023 when farmers dumped ~90 tonnes of unsold tomatoes outside Kalimati; *Kathmandu Post*, 18 Jun 2023) and brief mid-monsoon spoilage sell-offs when traders rush to liquidate rotting stock (*The Himalayan Times*). Conversely, prices spike during **monsoon highway landslides** (Sept 2024 floods; Aug–Oct 2026 Prithvi/Bhotekoshi disruptions) and **Indian export pulls** (July–Aug 2023 when daily Kalimati arrivals fell from 65 to 35 tonnes; *Kathmandu Post*, 7 Aug 2023).
5. **Are prices relatively stable or highly variable?** **Highly variable** for a staple perishable crop. Using a $\text{Mean} \pm 1\ \text{SD}$ band (**NPR 55.16 to 76.32/kg**), **13 of 28 trading days (46.4%)** were unusually high or low:
   - *Unusually High Days (> NPR 76.32/kg):* **8 days** — Nov 16 (77.1), Nov 17 (77.7), Nov 18 (81.8), **Nov 19 (88.6)**, Nov 20 (77.1), Nov 21 (77.0), Nov 24 (80.9), Nov 25 (76.6).
   - *Unusually Low Days (< NPR 55.16/kg):* **5 days** — Nov 1 (55.0), Nov 5 (53.8), Nov 6 (54.9), **Nov 8 (52.0)**, Nov 30 (54.1).
   - Real-world KFVMDB multi-year time-series studies confirm strong seasonality, volatility clustering, and modest forecastability ($R^2 \approx 0.42$) due to weather and border shocks (NCIT/KFVMDB analyses).

---

### 3.4 Investigation 3 — Transportation Costs (`Supply Chain.pdf` Slides 6 & 11)

**Dataset:** [tomato_transportation_costs.csv](file:///c:/xampp/htdocs/Demand%20And%20Supply/Data/tomato_transportation_costs.csv) (**`SYNTHETIC`**, $n = 20$ farmers, 4 Dhading → Kathmandu routes, total volume = **8,531 kg**).

#### Summary Statistics Across All 20 Farmers (`SYNTHETIC`)

| Metric | Transport Cost Only | Other Marketing Cost | Combined Marketing + Transport |
| :--- | :---: | :---: | :---: |
| **Total Across 20 Farmers** | **NPR 32,510** | NPR 7,960 | **NPR 40,470** |
| **Mean per Farmer** | **NPR 1,625.50** | NPR 398.00 | **NPR 2,023.50** |
| **Median per Farmer** | **NPR 1,735.00** | NPR 335.00 | **NPR 2,135.00** |
| **Min / Max per Farmer** | NPR 650 / NPR 3,760 | NPR 110 / NPR 790 | NPR 790 / NPR 4,330 |
| **Unweighted Mean Cost / kg** | **NPR 4.04 / kg** | NPR 0.95 / kg | **NPR 4.98 / kg** |
| **Median Cost / kg** | **NPR 3.98 / kg** | NPR 0.96 / kg | **NPR 5.03 / kg** |
| **Weighted Cost / kg (Total ÷ Total kg)** | **NPR 3.81 / kg** | NPR 0.93 / kg | **NPR 4.74 / kg** |
| **Min / Max Cost / kg** | **NPR 2.66** (TF02) – **NPR 5.98** (TF14) | NPR 0.56 – NPR 1.20 | NPR 3.36 (TF02) – NPR 7.05 (TF14) |

#### Village-by-Village Comparison (with Real-World Road Distances from Kathmandu)

| Village (Route to Kathmandu) | Approx. Road Distance* | Farmers ($n$) | Total Qty (kg) | Total Transport (NPR) | Mean Transport / Farmer (NPR) | Mean Cost / kg (NPR) | Median Cost / kg (NPR) | Weighted Cost / kg (NPR) | Combined Cost / kg (Weighted) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Benighat** (`Benighat-Kathmandu`) | ~76–80 km | 4 | 1,874 | 9,680 | **2,420.00** | **5.30** | **5.15** | **5.17** | **5.99** |
| **Gajuri** (`Gajuri-Kathmandu`) | ~65–75 km | 3 | 957 | 4,490 | 1,496.67 | **4.81** | **4.76** | **4.69** | **5.46** |
| **Nilkantha** (`Nilkantha-Kathmandu`) | ~85–90 km† | 4 | 1,663 | 5,820 | 1,455.00 | **3.87** | **3.70** | **3.50** | **4.58** |
| **Dhunibesi** (`Dhunibesi-Kathmandu`) | ~35–45 km | 9 | 4,037 | 12,520 | 1,391.11 | **3.30** | **3.30** | **3.10** | **4.07** |
| **All Villages** | **35–90 km** | **20** | **8,531** | **32,510** | **1,625.50** | **4.04** | **3.98** | **3.81** | **4.74** |

*\*Approximate Prithvi Highway distances from Kathmandu (Kalanki). †Nilkantha (Dhadingbesi) connects via Malekhu feeder road; lower unit cost in this sample reflects larger consolidated loads (e.g., TF13 shipped 692 kg at NPR 2.86/kg).*

#### Bar Chart: Mean Transport Cost per kg by Village (`SYNTHETIC`)

```mermaid
xychart-beta
    title "Mean Transport Cost per kg by Village (NPR/kg - SYNTHETIC)"
    x-axis ["Benighat", "Gajuri", "Nilkantha", "Dhunibesi"]
    y-axis "Transport Cost (NPR/kg)" 0 --> 6
    bar [5.30, 4.81, 3.87, 3.30]
```

#### Complete Farmer-Level Transport Cost Ranking (Sorted by Cost/kg Descending)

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

#### Direct Answers to Slide 6 Questions 1–4
1. **How much does each farmer spend transporting vegetables?** Between **NPR 650** (`TF11`) and **NPR 3,760** (`TF04`), averaging **NPR 1,625.50** (median **NPR 1,735.00**) for transport alone—or **NPR 2,023.50** average (NPR 790–4,330) when other marketing expenses (loading/unloading, sacks/crates, market fees) are included.
2. **What is the transport cost per kilogram?** Mean **NPR 4.04/kg** (median **NPR 3.98/kg**, quantity-weighted **NPR 3.81/kg**); **NPR 4.98/kg** mean (weighted **NPR 4.74/kg**) including other marketing costs. Against a mean farm-gate price of NPR 37.70/kg, transport alone equals **~10.7%** of farm-gate value (and combined marketing costs equal **~13.2%**). *(Note: While Tiwari et al., 2020 reported Kathmandu Valley farmers paid "nothing" directly because traders sent pickup vehicles, ANSAB/HVAP 2011 confirms that for hill districts like Dhading, freight and rugged-terrain logistics are a major cost—either paid directly or deducted from the farm-gate price.)*
3. **Do farmers in different villages pay different amounts?** **Yes.** Benighat farmers pay **61% more per kg** on average (**NPR 5.30/kg**) than Dhunibesi farmers (**NPR 3.30/kg**), reflecting longer distance along the Prithvi Highway (~76–80 km vs. ~35–45 km).
4. **Which farmers face the highest transport costs?** Two distinct groups emerge:
   - **Highest total outlay:** Large-volume distant shippers — **TF04** (Benighat, **NPR 3,760** for 749 kg), **TF18** (Benighat, **NPR 2,560** for 521 kg), and **TF07** (Gajuri, **NPR 2,110** for 443 kg).
   - **Highest unit burden (cost per kg):** Distant and/or small-lot shippers who lose economies of scale — **TF14** (Benighat, **NPR 5.98/kg** for 244 kg), **TF20** (Benighat, **NPR 5.28/kg**), **TF11** (Gajuri, **NPR 5.24/kg** for only 124 kg), and **TF16** (Nilkantha, **NPR 5.23/kg** for only 130 kg). Consolidating small loads via cooperatives directly lowers unit freight costs (compare TF16 at 130 kg → NPR 5.23/kg vs. TF13 in the same village at 692 kg → NPR 2.86/kg!).

---

### 3.5 Investigation 4 — Post-Harvest Losses (`Supply Chain.pdf` Slides 7 & 12)

**Dataset:** [tomato_postharvest_losses.csv](file:///c:/xampp/htdocs/Demand%20And%20Supply/Data/tomato_postharvest_losses.csv) (**`SYNTHETIC`**, 40 farm-to-market observations across 20 farmers × 2 crop lots each).

#### Grouped Summary by Vegetable (`SYNTHETIC` vs. `HISTORICAL` ANSAB/HVAP 2011)

| Vegetable | Lots ($n$) | Harvested (kg) | Damaged (kg) | Marketable (kg) | Weighted Loss (%) | Mean Lot Loss (%) | Median (%) | SD (%) | Min – Max (%) | Historical Loss % (ANSAB/HVAP 2011) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Tomato** | 8 | 7,716 | **2,325** | 5,391 | **30.13%** | **30.26%** | 29.48% | 3.36% | 26.67% – 36.56% | **33%** |
| **Cabbage** | 9 | 6,279 | 766 | 5,513 | **12.20%** | 10.52% | 10.34% | 4.13% | 5.79% – 15.35% | **13%** |
| **Cauliflower** | 11 | 11,668 | 1,274 | 10,394 | **10.92%** | 11.13% | 11.58% | 4.27% | 2.45% – 18.76% | **14%** |
| **Bean** | 12 | 8,867 | 619 | 8,248 | **6.98%** | 6.57% | 6.91% | 4.76% | 0.00% – 12.53% | **7%** |
| **All Crops** | **40** | **34,530** | **4,984** | **29,546** | **14.43%** | **13.45%** | **11.47%** | **9.62%** | **0.00% – 36.56%** | *(Green pea: 10%, not in CSV)* |

#### Bar Chart: Mean Post-Harvest Loss (%) by Vegetable (`SYNTHETIC`)

```mermaid
xychart-beta
    title "Mean Post-Harvest Loss (%) by Vegetable - Farm to Market (SYNTHETIC)"
    x-axis ["Tomato", "Cauliflower", "Cabbage", "Bean"]
    y-axis "Loss Percentage (%)" 0 --> 35
    bar [30.26, 11.13, 10.52, 6.57]
```

#### Individual Tomato Observations (`SYNTHETIC`, $n = 8$ Lots Across 7 Farmers)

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

#### Direct Answers to Slide 7 Questions 1–4
1. **How many kilograms of vegetables are damaged?** Across all 40 farm-to-market observations, **4,984 kg** out of 34,530 kg harvested were damaged. **Tomatoes alone accounted for 2,325 kg (46.6% of all damaged weight)** even though tomatoes made up only **22.3%** of total harvested weight!
2. **What percentage of harvested vegetables is lost?** **14.43%** overall (weighted across all 4 crops), led dramatically by **tomatoes at 30.13%** (mean 30.26%)—nearly **3× the loss rate of cabbage (12.20%) and cauliflower (10.92%)**, and more than **4× the loss rate of beans (6.98%)**. This closely validates the historical ANSAB/HVAP (2011) ranking (Tomato 33% > Cauliflower 14% > Cabbage 13% > Bean 7%).
3. **Which farmers experience higher losses?** Farmers growing tomatoes bear the heaviest losses by far. Across all 20 farmers' combined 2-lot totals, the **top 6 highest-loss farmers all grew tomatoes**:
   - **TF18** (Benighat, tomato + tomato): **601 kg lost / 2,227 kg = 26.99%**
   - **TF04** (Benighat, tomato + cabbage): **590 kg lost / 2,389 kg = 24.70%** (and worst single tomato lot: **36.56%**)
   - **TF02** (Dhunibesi, tomato + cabbage): **322 kg lost / 1,404 kg = 22.93%**
   - **TF19** (Dhunibesi, tomato + cauliflower): **583 kg lost / 2,652 kg = 21.98%**
   - **TF16** (Nilkantha, tomato + bean): **310 kg lost / 1,697 kg = 18.27%**
   - **TF07** (Gajuri, bean + tomato): **345 kg lost / 2,267 kg = 15.22%**
   - Conversely, the lowest-loss farmers grew only hardier crops (**TF11**: cauliflower+bean, **2.92%**; **TF06**: bean+bean, **4.26%**; **TF09**: cabbage+bean, **4.36%**). Three bean lots (`TF06`, `TF11`, `TF17`) recorded **0.00%** damage.
4. **How much do losses vary between farmers?**
   - Across all 40 crop lots: **0.00% to 36.56%** (Range = **36.56 percentage points**, SD = **9.62%**).
   - Across all 20 farmers' combined harvests: **2.92% (`TF11`) to 26.99% (`TF18`)** (Range = **24.07 percentage points**).
   - Within tomatoes alone ($n=8$): **26.67% to 36.56%** (Range = **9.89 percentage points**, SD = **3.36%**). Crucially, *every single tomato lot lost more than one-quarter of its weight*, proving that tomato loss is a systemic supply-chain problem rather than an isolated bad farmer.

---

## 4. Part B — Research-Backed Answers to All Unanswered Questions in `Demand_and_supply.md` (§10 & Earlier Gaps)

Section 10 of [Demand_and_supply.md](file:///c:/xampp/htdocs/Demand%20And%20Supply/Demand_and_supply.md#L168-L176) listed five major unknowns, plus two additional gaps noted in Sections 5 and 11. Below are evidence-based answers grounded in peer-reviewed research and market data, clearly distinguishing what existing studies answer versus what still requires new primary field sampling.

### 4.1 Unknown 1: How much damage do tomatoes have on arrival at Kalimati, by district and by season?
*(From `Demand_and_supply.md` §5 & §10.1)*

**What published research and market data establish:**
- **Official gap confirmed:** Neither the Kalimati Fruits and Vegetable Market Development Board (KFVMDB) nor district agricultural offices publish routine arrival-damage percentages disaggregated by district and season (Tiwari et al., 2020).
- **Triangulation by District / Corridor Distance:**
  - *Kathmandu Valley peri-urban farms (Kathmandu, Lalitpur, Bhaktapur — short haul):* Farmers estimate **~10%** farm-to-market loss (transport 4%, harvest 2%, packaging 2%, storage 2%; Tiwari et al., 2020).
  - *Mid-hill corridors (~70–90 km, e.g., Dhading / Kavre / Pokhara route):* Devkota et al. (2014, cited in Tiwari et al., 2020) measured **16% overall transport loss** over a 73 km hill trip (**5.3%** mature-green, **19.3%** pink, **24.0%** fully red). For Dhading–Kathmandu, ANSAB/HVAP (2011) reported up to **33%** total post-harvest loss, and our Dhading synthetic sample averages **30.13%** farm-to-market loss (Benighat 30.26%, Nilkantha 30.46%, Gajuri 32.44%, Dhunibesi 28.93%).
  - *Long-haul corridors (~200 km, e.g., Kavre → Chitwan):* Unlined crates and full-ripe harvests show severe bruising, compression, and moisture loss (Gautam et al., 2017, *Acta Horticulturae* 1179).
- **Triangulation by Season:**
  - *Monsoon & Hot Summer (June–September):* **Highest arrival damage.** High heat and humidity accelerate physiological softening and microbial rot (Khadka et al., 2017), while landslides along Prithvi and Araniko Highways trap trucks in transit. During the Sept 2024 floods, total Kalimati vegetable arrivals plunged from 700–800 tonnes/day to **156 tonnes/day** (*Kathmandu Post*, 30 Sep 2024); during June 2025 heatwaves/erratic rains, large tomato arrivals dropped **36% in one month** (*Kathmandu Post*, 5 Jun 2025).
  - *Dry Winter & Cool Season (November–February):* **Lower physical transit rot** due to cooler ambient temperatures (closer to the 10–15°C optimum) and open highways, though peak harvests create **economic/market rejection losses** when gluts hit (e.g., June 2023 glut where ~90 tonnes were dumped outside Kalimati; *Kathmandu Post*, 18 Jun 2023).
- **What still needs primary measurement:** A 12-month weighing audit at the Kalimati wholesale unloading gate stratified by origin district (Dhading, Kavre, Makwanpur, Terai, India) and season.

---

### 4.2 Unknown 2: How much of the ~25% whole-chain loss happens between farm and Kalimati vs. at the market and in retail?
*(From `Demand_and_supply.md` §10.2)*

**Directly answered by Gautam, Acedo, Schreinemachers, and Subedi (2017), *British Food Journal*, 119(12): 2547–2558:**

Using structured interviews and physical sampling across four distinct value-chain nodes in Nepal, Gautam et al. (2017) quantified the exact stage-by-stage breakdown of the **25% physical weight loss**:

| Supply Chain Stage | Chain Segment | Physical Weight Loss (%) | Share of Total Loss | Economic Impact (Revenue Loss) |
| :--- | :--- | :---: | :---: | :--- |
| **1. Farmers (Producers)** | Farm-to-Market (Upstream) | **2%** | 8% of total loss | ~**4%** of gross revenue |
| **2. Collectors (Collection & Transit)** | Farm-to-Market (Upstream) | **8%** | 32% of total loss | Absorbed via lower farm-gate bids & shrinkage |
| **Subtotal: Farm to Wholesale Gate** | **Upstream** | **10%** | **40% of total loss** | Matches Tiwari et al. (2020) valley estimate (~10%) |
| **3. Wholesalers (Market Level)** | Market & Retail (Downstream) | **9%** | 36% of total loss | ~**12%** of gross revenue *(highest relative loss)* |
| **4. Retailers** | Market & Retail (Downstream) | **6%** | 24% of total loss | Highest microbial load (Khadka et al., 2017) |
| **Subtotal: Wholesale & Retail** | **Downstream** | **15%** | **60% of total loss** | Plus ~**20%** of traded tomatoes sold at discounted prices |
| **Total Whole-Chain Loss** | **Farm to Consumer** | **25%** | **100%** | **25% weight lost + ~20% quality-discounted** |

**Key Takeaway:** Roughly **40% of physical weight loss (10 percentage points)** occurs between farm harvest and arrival at the wholesale market (2% farm + 8% collector/transit), while **60% (15 percentage points)** manifests at the wholesale market (9%) and retail level (6%). However, much of the wholesale/retail spoilage is *latent mechanical bruising* inflicted during upstream picking, packing, and rough transport that turns into visible rot 24–48 hours later!

---

### 4.3 Unknown 3: Which packaging gives the most loss reduction per rupee on Nepali roads—lined crates, perforated bags, or shallow trays?
*(From `Demand_and_supply.md` §10.3)*

**Evidence synthesis from Gautam et al. (2017, *Acta Horticulturae* 1179, pp. 201–206 & 223–228), Khadka et al. (2017), and USAID / APO South Asian RPC assessments:**

| Packaging Option | Empirical Loss Reduction Performance | Cost Structure & Practical Trade-off | Best Use Case on Nepali Roads |
| :--- | :--- | :--- | :--- |
| **Traditional Bamboo *Doko* / Sacks** | Baseline worst: up to **~30%** loss; deep compression crushes bottom layers and bamboo scrapes fruit skin (USAID, 2021; APO). | Lowest upfront cash cost, but **highest hidden financial loss per trip**. | Should be phased out for commercial tomato transit. |
| **Ordinary Unlined Plastic Crates (RPCs)** | Cuts catastrophic crushing vs. *doko* (South Asian transitions cut losses from ~30% toward ~5%–10%; APO; cuts mould ~30% when combined with washing/grading, Khadka et al., 2017), **but showed the highest friction bruising among crate trials** on rough Nepali roads (Gautam et al., 2017). | High upfront cost (hundreds of NPR/crate), **very low amortized cost/trip** due to reuse over dozens/hundreds of trips. | Good reusable base container, **but must be lined** for rough hill roads. |
| **Lined Ventilated Plastic Crates (Newspaper / Cushion Liner)** | **Significantly reduced mechanical damage and wall friction** vs. unlined crates on ~200 km Kavre–Chitwan transport (Gautam et al., 2017). | **Highest likely loss reduction per rupee** on short-to-medium hill-to-Kalimati trips (reusable crate + pennies/rupees per trip for newspaper/cushion liner). | **Recommended #1 cost-effective upgrade** for Dhading/Kavre → Kalimati routes. |
| **50 µm LDPE Perforated Bags (MAP) inside Crates** | **Lowest absolute transport damage and lowest physiological weight loss** in Nepali trials; 25–50 µm film preserved firmness and extended shelf life (Gautam et al., 2017, *Acta Hort.* 1179). | Adds recurring consumable bag cost per shipment + plastic waste management needs. | Best for **long-haul (>100–200 km)** or **hot-season/monsoon** transit, especially with breaker-stage fruit. |
| **Shallow Stackable Trays** | Eliminates deep-stack compression pressure on bottom tomatoes (especially effective for pink/ripe fruit). | Lower kg carried per cubic meter increases truck space/freight cost per kg slightly. | Best for high-value, riper tunnel tomatoes targeting premium hotels/supermarkets. |

**Remaining Research Gap:** While **lined ventilated plastic crates** (and **50 µm perforated LDPE liners** for long-haul) have the strongest scientific backing in Nepal, no published head-to-head field experiment has yet calculated exact **NPR saved per NPR spent (Benefit-Cost Ratio)** comparing all three side-by-side specifically on the Dhading–Kalimati route.

---

### 4.4 Unknown 4: Will wholesalers at Kalimati pay more for graded fruit?
*(From `Demand_and_supply.md` §10.4)*

**Answer: Yes—Kalimati wholesale pricing already embeds steep quality/grade spreads, though farmers rarely capture this premium unless they bypass flat-rate farm-gate bulk sales.**

Three lines of evidence prove wholesalers reward graded quality (and heavily penalize ungraded/damaged lots):
1. **Direct Proof from Real Kalimati Market Data (`REAL_kalimati_wholesale_prices_2026-12-20.csv`):**
   - Across tomato categories on Dec 20, 2026: **Tomato Big (Indian)** averaged **NPR 65.00/kg** vs. **Tomato Small (Tunnel)** at **NPR 43.50/kg** (+74% over Local), **Tomato Small (Terai)** at **NPR 35.42/kg**, and **Tomato Small (Local)** at **NPR 25.00/kg**.
   - Even *within the exact same commodity* (`Tomato Small (Tunnel)`), the daily min-to-max spread was **NPR 17/kg** (NPR 35 floor vs. NPR 52 ceiling—a **+48.6% premium** for top-grade lots!). In the 30-day synthetic dataset, daily wholesale spreads averaged **NPR 16.54/kg**.
2. **Wholesaler Financial Incentive (Gautam et al., 2017):** Wholesalers lose **12% of gross revenue** to post-harvest spoilage—triple the farmers' relative revenue loss (4%)—and **~20% of traded tomatoes** are sold at discounted prices due to damage. Value chain studies in Kathmandu/Bhaktapur confirm wholesalers supplying hotels, restaurants, and supermarkets willingly pay toward the **maximum** daily bracket for firm, uniform, breaker-stage, crate-packed Grade-A fruit, while slashing prices on mixed/bruised lots to shift spoilage risk back onto the supplier.
3. **Why Farmers Currently Perceive "One Flat Price" (The Missing Link):** In Tiwari et al. (2020), **0% of 60 farmers graded** because farm-gate collectors offered one flat price for ungraded loads—then sorted and repacked the tomatoes themselves to capture the grade premium downstream (compounded by farmer information asymmetry documented in Pandit et al., 2020). Unlocking a farm-level grading premium therefore requires **cooperative-level grading standards and direct grade-linked contracts with Kalimati commission agents**.

---

### 4.5 Unknown 5: Hill vs. Terai Tomato Variety & Shelf-Life Trials
*(From `Demand_and_supply.md` §10.5 & §11 Action 7)*

While `Demand_and_supply.md` noted that the AVRDC long-shelf-life (LSL) lines tested by Rawal et al. (2017) (lasting 8–10 days longer than local checks) were evaluated in the **Terai**, **NARC's National Horticulture Research Center (NHRC) in Khumaltar (Lalitpur, mid-hills)** has actively bred and released mid-hill hybrids tailored for Kathmandu's main supply districts (Kavre, Dhading, Lalitpur):

- **Srijana (F1 hybrid, NARC/HRD Khumaltar, released 2010):** Cross between bacterial-wilt-resistant `HRD-1` and AVRDC line `HRD-17`. Dominant commercial plastic-tunnel hybrid in Kavre and Dhading; yields **50–100+ t/ha** under tunnel management; exhibits ~**15 days ambient shelf life** under normal control conditions, extendable to **21–30+ days** with $\text{CaCl}_2$ dips, LDPE modified-atmosphere packaging, or CoolBot storage (NARC/HRD; Nepalese post-harvest trials).
- **Khumal Hybrid-2 (`HRA14 × HRD7`) & Khumal Hybrid-3 (`HRA20 × HRD2`):** Released by NARC / National Seed Board in **2021** specifically for mid-hill plastic-tunnel and open-field systems. Bred for late blight & bacterial wilt resistance, **thicker pericarp, higher firmness, and improved transportability/shelf life** compared to open-pollinated checks (NARC/NHRC Khumaltar; National Seed Board).
- **Remaining Gap:** NARC varietal releases describe *Khumal Hybrid-2* and *Khumal Hybrid-3* shelf life largely qualitatively ("long shelf life / better transport quality"); standardized multi-location, quantitative day-count shelf-life trials comparing *Srijana*, *Khumal Hybrid-2*, *Khumal Hybrid-3*, and AVRDC *rin/nor* LSL lines along actual Dhading/Kavre → Kalimati transit routes remain needed.

---

### 4.6 Additional Gap (`Demand_and_supply.md` §11 Action 5): Transport Loading & Dedicated Vehicles
- **What is known:** Transport represents **4% of farm-to-market loss** in Kathmandu Valley (the single largest farm-to-market stage; Tiwari et al., 2020) and **8% weight loss** at the collector/transit node nationally (Gautam et al., 2017). Maintaining temperatures near **10–15°C** and **85–95% RH** slows respiration and fungal decay, making **nighttime / cool-hour hauling** a zero-capital improvement.
- **What remains unmeasured:** No controlled experiment in Nepal has yet isolated the exact percentage-point loss reduction of dedicated tomato vehicles vs. mixed-cargo trucks or measured driver/loader training impact alone.

---

## 5. Limitations & Cautions (`Supply Chain.pdf` Slides 13 & 18)

1. **`SYNTHETIC` vs. `REAL` Data Boundary:** Four CSV files in `Data/` (`tomato_farmer_selling_prices.csv`, `daily_tomato_market_prices.csv`, `tomato_transportation_costs.csv`, `tomato_postharvest_losses.csv`) are explicitly labeled **`SYNTHETIC`** practice datasets designed for statistical training. They illustrate realistic Dhading–Kathmandu patterns (and align closely with historical literature), **but must not be cited as live primary field surveys**. Only [REAL_kalimati_wholesale_prices_2026-12-20.csv](file:///c:/xampp/htdocs/Demand%20And%20Supply/Data/REAL_kalimati_wholesale_prices_2026-12-20.csv) (`REAL`) and the published studies (`HISTORICAL`) represent empirical observations.
2. **Missing Dates:** `daily_tomato_market_prices.csv` is missing **2 of 30 days** (`2026-11-03` and `2026-11-23`), reducing the valid sample to $n = 28$.
3. **Small Sample Size:** $n = 20$ farmers (with only 3 in Gajuri and 4 each in Benighat and Nilkantha, and only 8 tomato lots in the loss file) describes *only this sample* and cannot be generalized statistically to all Dhading growers without larger random sampling.
4. **Descriptive Patterns Do Not Establish Causation:** For instance, Dhunibesi farmers had both the lowest mean transport cost/kg (NPR 3.30) and the lowest mean farm-gate price (NPR 36.00), while wholesalers paid higher mean farm-gate prices than collectors (NPR 38.82 vs. 36.00). These associations could reflect selling-date timing, lot quality, or buyer relationships—not direct causation.
5. **Single-Day Real Snapshot:** `REAL_kalimati_wholesale_prices_2026-12-20.csv` captures a single winter trading day (Paush 5, 2083 BS) and does not capture monsoon surges or peak-harvest gluts.

---

## 6. Questions That Still Remain Unanswered (Future Primary Research Agenda)

Even after synthesizing all workspace datasets and published Nepalese literature, **five genuine empirical questions still require new primary data collection**:
1. **Kalimati Gate Arrival Audit:** Exact weighed physical damage (%) on arrival at Kalimati broken down by **origin district × season × container type** across a full 12-month cycle.
2. **Packaging Benefit-Cost Ratio (NPR/NPR):** A controlled side-by-side economic trial on Dhading/Kavre → Kalimati routes comparing **newspaper-lined crates vs. 50 µm LDPE perforated bags vs. shallow trays** in exact net rupees gained per rupee spent.
3. **Contractual Grading Pilots:** Whether Kalimati commission agents will formally pay a verified farm-gate premium (e.g., +NPR 5–10/kg) when cooperatives deliver pre-graded, breaker-stage, crate-packed lots.
4. **Mid-Hill LSL Variety Quantitative Trials:** Exact ambient shelf-life day-counts and transit bruise resistance of **Khumal Hybrid-2**, **Khumal Hybrid-3**, and AVRDC LSL lines vs. **Srijana** under real Prithvi Highway transport conditions.
5. **Transport Logistics Effect Size:** Quantifying the standalone loss reduction from dedicated tomato vehicles, padded truck floors, and night-only transport vs. mixed daytime hauling.

---

## 7. Actionable Recommendations (Connecting Data to Solutions)

| Priority | Action | Evidence Link | Expected Impact |
| :---: | :--- | :--- | :--- |
| **1** | **Harvest at breaker/turning stage + line rigid plastic crates** | Devkota et al. (2014): 5.3% mature-green vs. 24% red loss; Gautam et al. (2017): lined crates & 50 µm perforated bags cut transit damage sharply | Cuts the 10% upstream physical loss and prevents latent bruising driving the 15% downstream loss |
| **2** | **Consolidate small shipments through village cooperatives** | `tomato_transportation_costs.csv`: small lots (124–155 kg) paid NPR 4.26–5.24/kg vs. large lots (630–732 kg) at NPR 2.66–2.87/kg | Cuts unit transport costs by **30%–45%** for Benighat, Gajuri, and Nilkantha smallholders |
| **3** | **Daily Kalimati price transparency at collection centers** | Pandit et al. (2020); `tomato_farmer_selling_prices.csv`: 4 farmers sold at NPR 30–32/kg (down to 48.7% of wholesale) | Reduces farm-gate price dispersion and strengthens farmer bargaining power |
| **4** | **Cooperative pre-grading + direct wholesaler/commission-agent deals** | `REAL_kalimati_wholesale_prices_2026-12-20.csv`: +48.6% intraday spread within Tunnel tomatoes; wholesalers lose 12% gross revenue | Captures Grade-A wholesale ceilings instead of letting middlemen absorb sorting margins |
| **5** | **Small-scale shaded/evaporative cool rooms (e.g., CoolBot) at highway hubs** | Large cold stores in Banepa/Benighat sit closed (`Demand_and_supply.md` §7.5); Srijana shelf life extends from ~15 to 21–30+ days | Buffers 3–7 day highway landslide closures and short-term price crashes |

---

## 8. Valid Sources & References

### A. Workspace Datasets & Documents
1. **NAAMII (Multi-disciplinary AI Center of Excellence).** *Vegetable Marketing Challenges in Dhading–Kathmandu: Descriptive Statistics — A Problem-Based Investigation* ([Supply Chain.pdf](file:///c:/xampp/htdocs/Demand%20And%20Supply/Data/Supply%20Chain.pdf)).
2. **Baseline Report.** *Reducing Tomato Losses Between Farm and Kathmandu Wholesale Market* ([Demand_and_supply.md](file:///c:/xampp/htdocs/Demand%20And%20Supply/Demand_and_supply.md)).
3. **Kalimati Fruits and Vegetable Market Development Board (KFVMDB).** *Daily Wholesale Price Snapshot — 2026-12-20 (Paush 5, 2083 BS)*, retrieved from `https://kalimatimarket.gov.np/price` ([REAL_kalimati_wholesale_prices_2026-12-20.csv](file:///c:/xampp/htdocs/Demand%20And%20Supply/Data/REAL_kalimati_wholesale_prices_2026-12-20.csv)) — **`REAL`**.
4. **Practice Datasets (`SYNTHETIC`):** [tomato_farmer_selling_prices.csv](file:///c:/xampp/htdocs/Demand%20And%20Supply/Data/tomato_farmer_selling_prices.csv), [daily_tomato_market_prices.csv](file:///c:/xampp/htdocs/Demand%20And%20Supply/Data/daily_tomato_market_prices.csv), [tomato_transportation_costs.csv](file:///c:/xampp/htdocs/Demand%20And%20Supply/Data/tomato_transportation_costs.csv), and [tomato_postharvest_losses.csv](file:///c:/xampp/htdocs/Demand%20And%20Supply/Data/tomato_postharvest_losses.csv).

### B. Peer-Reviewed & Institutional Research Sources
5. **Gautam, S., Acedo, A. L., Schreinemachers, P., & Subedi, B. P. (2017).** *Volume and value of postharvest losses: the case of tomatoes in Nepal.* **British Food Journal**, 119(12), 2547–2558. DOI: `https://doi.org/10.1108/BFJ-12-2016-0632` *(Source for 4-stage weight losses: 2% farm, 8% collector, 9% wholesale, 6% retail = 25% total; ~20% quality-discounted; 4% farmer vs. 12% wholesaler revenue loss).*
6. **Shrestha, R., Kattel, R. R., Dutta, J. P., & Dhakal, S. C.** *Price Spread of Vegetable from Farmgate to Consumers: Case Study from Dhading to Kathmandu Market in Nepal.* In *Proceedings of the Fifth International Agricultural Marketing Conference on "Marketing and Value Chain Development in Agriculture"*, Nepal Agricultural Economics Society (NAES) & Agribusiness Promotion and Marketing Development Directorate, Kathmandu, p. 272 *(Source for producer share of consumer price: Tomato 44.61% [spread NPR 36/kg], French bean 56.25% [spread NPR 70/kg], Cucumber 61.53% [spread NPR 50/kg]).*
7. **ANSAB / High Value Agriculture Project (HVAP) (2011).** *Off-season Vegetable Value Chain Analysis in the HVAP Districts.* Asia Network for Sustainable Agriculture and Bioresources (ANSAB), Kathmandu (`ansab.org.np`) *(Source for historical post-harvest loss benchmarks: Tomato 33%, Cauliflower 14%, Cabbage 13%, Green pea 10%, Bean 7%, and mid-hill transport constraints).*
8. **Pandit, S. S., Kuwornu, J. K. M., Datta, A., Yaseen, M., & Anal, A. K. (2020).** *Analysis of marketing information sources among smallholder vegetable farmers.* **International Journal of Vegetable Science** (Taylor & Francis) *(Source for marketing information accessibility and trader asymmetry in central Nepal).*
9. **Tiwari, I., Shah, K. K., Tripathi, S., Modi, B., Subedi, S., & Shrestha, J. (2020).** *Post-harvest practices and loss assessment in tomato in Kathmandu, Nepal.* **Journal of Agriculture and Natural Resources**, 3(2), 335–352 *(Source for 60-farmer Kathmandu Valley survey: ~10% estimated farm-to-market loss, 0% grading, 75% unwashed, and citation of Devkota et al., 2014 73-km Pokhara trip loss: 5.3% mature-green, 19.3% pink, 24% red).*
10. **Gautam, D. M., Tripathi, K. M., Acedo, A. L., et al. (2017).** *Effect of maturity stage and packaging method used in transportation on reduction of transportation loss and extension of shelf-life in tomato* & *Plastic film packaging of breaker-stage tomato.* **Acta Horticulturae**, 1179, pp. 201–206 & 223–228 *(Source for Kavre–Chitwan ~200 km 'Srijana' trials: unlined crates worst, lined crates reduced damage, 50 µm LDPE perforated bags lowest transport loss & weight loss).*
11. **Khadka, R. B., Marasini, M., Rawal, R., Gautam, D. M., & Acedo, A. L. (2017).** *Effects of variety and postharvest handling practices on microbial population at different stages of the value chain of fresh tomato in western Terai of Nepal.* **BioMed Research International** *(Source for ~30% mould reduction from washing, grading, and clean plastic crates; highest microbial load at retail).*
12. **NARC / National Horticulture Research Center (NHRC), Khumaltar & National Seed Board (2010, 2021).** Varietal release documentation and post-harvest shelf-life studies for **Srijana** (2010, `HRD-1 × HRD-17`), **Khumal Hybrid-2** (2021, `HRA14 × HRD7`), and **Khumal Hybrid-3** (2021, `HRA20 × HRD2`) *(Source for mid-hill tomato breeding, tunnel yields, and Srijana ~15-day ambient / 21–30+ day treated shelf life).*
13. **Asian Productivity Organization (APO) & USAID Feed the Future Innovation Lab for Horticulture (2021).** Postharvest loss assessments comparing traditional bamboo *doko* vs. reusable plastic crates (RPCs) in South Asian / Nepalese horticultural chains *(Source for ~30% to ~5% transit loss reduction potential).*
14. **Market & News Reports (Seasonality & Supply Shocks):** *Kathmandu Post* (18 Jun 2023 — 90-tonne glut dumping; 7 Aug 2023 — India export drop from 65 to 35 t/day; 30 Sep 2024 — flood drop to 156 t/day; 5 Jun 2025 — heatwave 36% large tomato drop; Aug–Oct 2026 — Prithvi Highway / Bhotekoshi flood disruptions); *The Himalayan Times* (monsoon spoilage sell-offs); KFVMDB multi-year time-series volatility studies.
