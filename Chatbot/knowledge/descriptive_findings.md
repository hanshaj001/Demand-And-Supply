# Descriptive Findings

The CSV was inspected without changing the original copy. Cleaning and verification found 20 rows and 6 columns, no missing values, and no duplicate rows.

| Measure | Total or value |
|---|---|
| Transported quantity | 8,531 kg |
| Sold quantity | 7,379 kg |
| Quantity gap | 1,152 kg less sold than transported |
| Mean transported quantity | 426.55 kg |
| Mean transport cost | NPR 4.299/kg |
| Mean sold quantity | 368.95 kg |
| Transported range | 124 to 732 kg |
| Transport cost range | NPR 2.66 to 6.39/kg |
| Sold quantity range | 217 to 544 kg |

The `df.drop_duplicates().describe()` summary has 20 observations for each numeric field. Exact standard deviations are 188.428815 kg for transported quantity, NPR 1.239316/kg for transport cost, and 90.142271 kg for sold quantity.
