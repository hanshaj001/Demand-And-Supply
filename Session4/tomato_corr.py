
import io
import matplotlib.pyplot as plt
import pandas as pd

csv_text = """farmer_id,village,buyer_type,transported_kg,transport_cost_per_kg,sold_kg
TF01,Benighat,Wholesaler,285,6.39,225
TF02,Benighat,Cooperative,191,5.69,480
TF03,Dhunibesi,Collector,155,4.26,544
TF04,Benighat,Cooperative,562,5.29,322
TF05,Dhunibesi,Wholesaler,398,3.31,334
TF06,Benighat,Collector,680,3.75,461
TF07,Dhunibesi,Wholesaler,593,3.12,398
TF08,Dhunibesi,Collector,558,3.05,297
TF09,Dhunibesi,Wholesaler,631,3.03,329
TF10,Dhunibesi,Wholesaler,312,3.21,379
TF11,Dhunibesi,Wholesaler,124,3.47,490
TF12,Benighat,Cooperative,383,5.45,404
TF13,Benighat,Collector,245,6.0,369
TF14,Benighat,Wholesaler,580,4.4,217
TF15,Benighat,Wholesaler,237,5.99,381
TF16,Dhunibesi,Wholesaler,732,2.66,452
TF17,Dhunibesi,Collector,362,3.41,399
TF18,Dhunibesi,Wholesaler,529,3.47,222
TF19,Benighat,Cooperative,344,5.99,320
TF20,Benighat,Wholesaler,630,4.04,356"""

df = pd.read_csv(io.StringIO(csv_text))

cost_by_village = df.groupby("village")["transport_cost_per_kg"].mean()
print(cost_by_village)

cols = ["transported_kg", "transport_cost_per_kg", "sold_kg"]
corr = df[cols].corr()
print(corr.round(3))

plt.figure(figsize=(6, 4.5))
plt.imshow(corr, cmap="coolwarm", vmin=-1, vmax=1)
plt.colorbar(label="Correlation (r)")
plt.xticks(range(len(cols)), cols, rotation=20, ha="right")
plt.yticks(range(len(cols)), cols)
for i in range(len(cols)):
    for j in range(len(cols)):
        plt.text(j, i, f"{corr.iloc[i, j]:.2f}", ha="center", va="center", color="black")
plt.title("Tomato Numeric Correlation Matrix")
plt.tight_layout()
plt.show()
