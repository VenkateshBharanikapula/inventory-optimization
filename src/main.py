import pandas as pd
import numpy as np

model = pd.read_parquet(
    r"C:\Projects\03_inventory_optimization\data\processed\inventory_optimization_model.parquet"
)

# thresholds
model["understock_flag"] = (model["avg_stock"] < model["reorder_point"]).astype(int)

# Overstock threshold: ROP + 30 days of demand
model["overstock_threshold"] = model["reorder_point"] + (model["avg_daily_demand"] * 30)
model["overstock_flag"] = (model["avg_stock"] > model["overstock_threshold"]).astype(int)

# Suggested reorder quantity
model["suggested_reorder_qty"] = np.maximum(0, (model["reorder_point"] - model["avg_stock"]).round()).astype(int)

# Quick summary
print("Understock rate:", model["understock_flag"].mean().round(3))
print("Overstock rate:", model["overstock_flag"].mean().round(3))

print("\nTop 10 understock (highest reorder qty):")
print(model.sort_values("suggested_reorder_qty", ascending=False).head(10)[
    ["product_id", "avg_stock", "reorder_point", "suggested_reorder_qty"]
])

# Save final model
model.to_parquet(
    r"C:\Projects\03_inventory_optimization\data\processed\inventory_flags.parquet",
    index=False
)

print("\nSaved: inventory_flags.parquet")

# Export CSV for Excel & Power BI
model.to_csv(
    r"C:\Projects\03_inventory_optimization\data\processed\inventory_flags.csv",
    index=False
)

print("CSV export complete.") 
