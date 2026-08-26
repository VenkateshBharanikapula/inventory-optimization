import pandas as pd

in_path = r"C:\Projects\03_inventory_optimization\data\processed\inventory_flags.csv"
out_path = r"C:\Projects\03_inventory_optimization\reports\top_20_reorder_actions.csv"

df = pd.read_csv(in_path)

top20 = (
    df[df["suggested_reorder_qty"] > 0]
    .sort_values("suggested_reorder_qty", ascending=False)
    .head(20)[["product_id", "avg_stock", "reorder_point", "suggested_reorder_qty"]]
)

top20.to_csv(out_path, index=False)
print("Saved:", out_path) 
