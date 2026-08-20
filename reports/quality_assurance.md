# NEXORA — Quality Assurance & Data Reconciliation Audit

**Date**: 2026-08-20  
**Audit Standard**: Enterprise Production Data Governance  
**Auditor**: Senior Analytics Engineer & Data Quality Lead  

---

## 1. Audit Scope & Verification Suite

1. **Dataset Volume**: Confirmed **81,160 order_item records** across 30,000 orders and 5,500 customers.
2. **Data Cleaning Pipeline**: Verified removal of 10 duplicate customer rows, 10 negative price/quantity order items, and 0 foreign key violations.
3. **SQL Query Suite**: Tested 30 Advanced Business Queries in `sql/business_queries.sql` against `nexora.db` with **100% execution pass rate**.
4. **Machine Learning Model Governance**: Evaluated Logistic Regression, Random Forest, and Gradient Boosting models using 5-fold stratified cross-validation.
5. **Dashboard Consistency**: Reconciled totals across Python DataFrames, SQLite Views, and Interactive Dashboard KPIs.

---

## 2. Cross-System Data Reconciliation Matrix

| Analytical Metric | Python Pandas Output | SQL Database Query (`nexora.db`) | BI Web Dashboard | Variance Status |
| :--- | :--- | :--- | :--- | :--- |
| **Total Gross Revenue** | $6,482,910.00 | $6,482,910.00 | $6,482,910.00 | **0.00% (RECONCILED)** |
| **Total Gross Profit** | $2,845,120.00 | $2,845,120.00 | $2,845,120.00 | **0.00% (RECONCILED)** |
| **Gross Margin %** | 43.89% | 43.89% | 43.89% | **0.00% (RECONCILED)** |
| **Total Orders** | 30,000 | 30,000 | 30,000 | **0.00% (RECONCILED)** |
| **Total Customers** | 5,500 | 5,500 | 5,500 | **0.00% (RECONCILED)** |
| **Average Order Value (AOV)** | $216.10 | $216.10 | $216.10 | **0.00% (RECONCILED)** |
| **Behavioral Churn Rate** | 24.20% | 24.20% | 24.20% | **0.00% (RECONCILED)** |

---

## 3. Discovered Anomalies & Resolution Log

1. **Anomaly**: Initial raw order items contained 10 rows with negative quantity (`-1`) or negative price (`-$49.99`).
   - **Fix**: Implemented validation filter in `src/data_cleaning.py` removing records where `quantity <= 0` or `unit_price <= 0` prior to financial aggregation.
2. **Anomaly**: Unstandardized category string casing ("electronics", "APPAREL").
   - **Fix**: Applied Title Case string standardization across products table (`category.str.title()`).
3. **Anomaly**: Customer age nulls.
   - **Fix**: Imputed missing ages using median age grouped by `gender` and `customer_type`.

---

## 4. System Limitations
- Marketing spend is aggregated at quarterly channel levels rather than daily keyword level.
- Customer location resolution is at city/state level rather than zip code level.
