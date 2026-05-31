# Inventory Optimization & Stock Risk Analysis

**End-to-End Analytics Project | Python • SQL Server • Excel • Power BI**

---

## Project Objective

This project builds a structured inventory optimization framework to minimize stockouts, reduce overstock risk, and improve reorder planning decisions.

The solution demonstrates how data-driven inventory modeling can support proactive replenishment strategies and operational efficiency.

---

## Business Problem

Poor inventory planning leads to:

- Lost revenue from stockouts  
- Excess holding costs from overstock  
- Inefficient working capital usage  
- Reactive instead of predictive replenishment  

This project identifies high-risk SKUs, calculates safety stock and reorder points, and provides actionable insights for inventory management.

---

## Dataset

- 2,800 synthetic records  
- Daily inventory and demand signals  

Includes:

- Product ID  
- Current stock  
- Daily demand  
- Lead time  
- Supplier reliability  
- Promotion indicators  
- Weather impact  
- Stockout risk  

The dataset simulates realistic supply chain dynamics.

---

## Technology Stack

### Python (pandas, numpy, matplotlib)

Used for:

- Data cleaning and transformation  
- Feature engineering  
- Safety stock calculation  
- Reorder point modeling  
- Risk classification  
- Exporting reporting datasets  

### SQL Server (SSMS)

Used for:

- KPI validation  
- Reorder priority extraction  
- Risk severity segmentation  
- Operational reporting queries  

### Excel

Used to build:

- Interactive Reorder Point Calculator  
- Scenario modeling (service level, review period adjustments)  

### Power BI

Used to create:

- Inventory Risk Dashboard  
- KPI monitoring visuals  
- Reorder action prioritization  
- Executive-level summary insights  

---

## Analytical Workflow

### 1. Data Cleaning

- Standardized date fields  
- Encoded categorical variables  
- Validated numeric types  

### 2. Feature Engineering

- Average daily demand per SKU  
- Average stock per SKU  
- Average lead time per SKU  

### 3. Safety Stock Model

Safety Stock = Z × σ × √Lead Time  

Where:

- Z = 1.65 (95% service level)  
- σ = Demand standard deviation  
- Lead Time = Average supplier lead time  

### 4. Reorder Point (ROP)

ROP = (Average Daily Demand × Lead Time) + Safety Stock  

### 5. Risk Classification

- Understock: Current Stock < ROP  
- Overstock: Current Stock > (ROP + 30 days demand)  
- Suggested Reorder Quantity = max(0, ROP − Current Stock)  

---

## Key Results

- **Total SKUs:** 2,800  
- **Understock Rate:** 78.6%  
- **Overstock Rate:** 0.9%  
- **Total Reorder Requirement:** 1,055,849 units  

### Observations

- Majority of SKUs are below optimal reorder thresholds.  
- Overstock exposure is minimal.  
- High-priority SKUs require 1,500+ unit replenishment.  
- Immediate structural improvements in replenishment planning are recommended.  

---

## Deliverables

### Python Outputs

- Processed feature dataset  
- Inventory risk flags dataset  
- Top 20 reorder priority list  
- Risk summary visualization  

### SQL Outputs

- KPI summary queries  
- Reorder priority ranking  
- Severity segmentation logic  

### Excel Deliverable

- Dynamic Reorder Point Calculator  
- Adjustable service level modeling  

### Power BI Dashboard

Includes:

- Inventory risk overview  
- Understock vs Overstock distribution  
- Total reorder requirement  
- Reorder action priority table  

---

## Repository Structure

```
03_inventory_optimization/
├── data/
│   ├── raw/
│   └── processed/
├── src/
│   ├── main.py
│   ├── analysis/
│   ├── viz/
│   └── sql/
├── excel/
├── powerbi/
├── reports/
└── README.md
```

---

## Business Impact

This framework demonstrates how inventory analytics can:

- Reduce stockout-related revenue loss  
- Optimize safety stock allocation  
- Improve working capital efficiency  
- Enable proactive replenishment planning  
- Support executive-level decision dashboards  

---

## Skills Demonstrated

- Inventory optimization modeling  
- Statistical safety stock design  
- SQL aggregation and segmentation  
- Dashboard development  
- Cross-tool integration  
- End-to-end analytics project structuring  

---

## Future Enhancements

- Time-series demand forecasting  
- Economic Order Quantity (EOQ) modeling  
- Multi-warehouse simulation  
- Automated ETL pipeline  
- Dynamic service-level optimization  

---

This project represents a complete end-to-end inventory analytics solution suitable for retail or supply chain environments.