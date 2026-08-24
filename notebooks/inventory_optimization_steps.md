# Inventory Optimization – Workflow Notes

## Workflow
1. Load raw CSV and validate schema (Python)
2. Clean + standardize fields (date parsing, yes/no encoding)
3. Create product-level features:
   - Avg daily demand
   - Avg stock
   - Avg lead time
4. ABC analysis (demand contribution)
5. Safety stock + reorder point model
6. Risk flags:
   - Understock vs ROP
   - Overstock vs threshold
   - Suggested reorder quantity
7. Export dataset for Power BI + SQL Server
8. Excel reorder point calculator for scenario testing
9. Power BI dashboard for monitoring

## Outputs
- `data/processed/inventory_flags.csv`
- `excel/reorder_point_calculator.xlsx`
- `powerbi/inventory_optimization_dashboard.pbix`
- `src/sql/inventory_queries.sql`

## KPI Targets (baseline from model)
- Understock Rate: 78.6%
- Overstock Rate: 0.9%
- Total Reorder Requirement: 1,055,849 
