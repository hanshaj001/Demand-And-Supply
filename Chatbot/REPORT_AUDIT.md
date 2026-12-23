# Report Audit

## Review of what the group achieved

The group investigated tomato demand and supply, transport costs, village differences, buyer groups, quantity consistency, and post-harvest losses in the Dhading-Kathmandu supply chain.

The main sources inspected were `Session4/Data_Quality.md`, `member1_load_cost.md`, `member2_village_drilldown.md`, `member3_consistency_audit.md`, `Demand_and_supply.md`, `Supply_Chain_Research_Report.md`, and `Session4/demand_supply_data.csv`. `Session5/Naamii_Agri_Chatbot.pdf` was not treated as a data source because the requested workflow text superseded PDF use.

The CSV is a synthetic practice dataset with 20 tomato-farmer records and 6 columns: farmer ID, village, buyer type, transported kilograms, transport cost per kilogram, and sold kilograms. It has no missing values and no duplicate rows. Verified totals are 8,531 kg transported and 7,379 kg sold. The mean transported quantity is 426.55 kg, the mean transport cost is NPR 4.299/kg, and the mean sold quantity is 368.95 kg.

The reports calculate a pooled negative association between transported load and cost (`r = -0.50`, `p = 0.0248`), strong negative within-village associations (`r = -0.8994` in Benighat and `r = -0.7898` in Dhunibesi), and a village cost gap of NPR 2.00/kg. They also find 8 over-sold rows and a 1,152 kg net transport-sold gap. The project documents the synthetic nature of the data, no date or load-ID fields, small samples, correlation rather than causation, and unresolved quantity mismatches.

## Nine limitation types

1. **Static reports:** The findings are fixed Markdown and charts; they do not answer new calculations unless a future version loads the CSV.
2. **Predefined tables:** Most answers are limited to prepared averages, comparisons, and audit tables.
3. **Hard-to-read statistics:** Raw correlation and descriptive tables need simple explanations and units.
4. **Hidden underlying data:** A reader cannot easily inspect each row or recompute a slice from the report alone.
5. **No personalisation:** The reports do not adapt recommendations to an individual farmer's load, buyer, village, or resources.
6. **Coverage and quality:** The CSV has only 20 synthetic records, no dates or load IDs, and unresolved mismatches.
7. **Association vs. cause:** Load size and village differences are associated with cost, but causes were not experimentally tested.
8. **Past vs. future:** The dataset does not provide a valid forecasting series or future observations.
9. **Evidence gaps:** Distance, road conditions, vehicle type, trip sharing, dates, and field measurements are missing.

## Group Activity table

| Farmer's question | Report answer | Evidence available | Additional information needed | Label |
|---|---|---|---|---|
| What is happening? | Partly | 20-row transport/cost/sales summary and village averages | Verified field records, dates, loads, and market observations | Supported finding |
| How does it differ by location or group? | Yes | Benighat/Dhunibesi costs and buyer quantity totals | Representative real-world samples and route variables | Supported finding |
| What factors may be associated with the problem? | Partly | Load size correlation and proposed route factors | Distance, roads, vehicle type, trip sharing, bargaining | Possible explanation |
| Why did the problem happen? | No | Reports identify candidate factors | Causal field or experimental evidence | Unknown |
| What will happen next? | No | Past static summaries only | 2-3 years of dated observations and a tested forecast method | Unknown |
| What should I do in my own situation? | Partly | General loading and quality practices | Farm size, route, vehicle, buyer, crop timing, and agronomist advice | Possible explanation |

## Two problems

**Access problem:** A chatbot can make findings easier to find, translate them into simple or local-language explanations, accept follow-up questions, and guide users to relevant reports or data summaries.

**Evidence problem:** A chatbot cannot repair missing or inconsistent data, prove causation from correlation, forecast with insufficient observations, or replace agronomists and field validation.
