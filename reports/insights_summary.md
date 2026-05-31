# Inventory Optimization – Insights Summary

## Objective
Optimize inventory levels to minimize stockouts and overstock by defining reorder points, safety stock, and action priorities.

## Data
Synthetic daily inventory + demand signals (2,800 records).

## Key Results
- Understock rate: **78.6%**
- Overstock rate: **0.9%**
- Total reorder requirement: **1,055,849 units**
- Top priority SKUs require 1,500+ units replenishment.

## Recommendations
1. Prioritize replenishment for high reorder quantities (Top 20 list from SQL/Python).
2. Review lead-time planning for long-lead items (safety stock impact).
3. Implement weekly review cycle using Excel calculator + Power BI monitoring.

## Deliverables
- Python model outputs (Parquet/CSV)
- Excel ROP calculator
- Power BI dashboard
- SQL Server queries (KPIs + action lists)