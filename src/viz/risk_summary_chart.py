import pandas as pd
import matplotlib.pyplot as plt

path = r"C:\Projects\03_inventory_optimization\data\processed\inventory_flags.csv"
df = pd.read_csv(path)

understock = df["understock_flag"].mean() * 100
overstock = df["overstock_flag"].mean() * 100

labels = ["Understock %", "Overstock %"]
values = [understock, overstock]

plt.figure(figsize=(6, 4))
plt.bar(labels, values)
plt.ylabel("Percent")
plt.title("Inventory Risk Summary")
plt.tight_layout()

out_path = r"C:\Projects\03_inventory_optimization\reports\risk_summary.png"
plt.savefig(out_path, dpi=200)
print("Saved:", out_path)

plt.show() 
