# NEXORA — Analytics & Interview Preparation Guide

This guide is designed for **Data Analyst / Analytics Engineer / Business Analyst / BI Developer** job interviews.

---

## 🎙️ 1. The 2-Minute Project Elevator Pitch

> *"In my project, **Nexora**, I built an end-to-end production-quality analytics system for a multi-category e-commerce company processing over **81,000 order transactions** and **$6.48 Million in gross revenue** across 5,500 customers.
> 
> Management was facing three core challenges: understanding customer churn drivers, identifying unprofitable high-volume products, and optimizing marketing channel spend.
> 
> To solve this, I designed a complete data pipeline starting with Python and Pandas for raw data cleaning and anomaly detection. I built a relational database model in SQLite with primary/foreign key constraints and wrote over **30 advanced business SQL queries** using CTEs, window functions like `RANK` and `LAG`, and rolling averages.
> 
> On top of the database, I built an analytical engine featuring **RFM customer segmentation**, **monthly cohort retention heatmaps**, and **predictive Customer Lifetime Value (CLV)** modeling. I then trained a **Gradient Boosting machine learning model** that achieved an **0.884 ROC-AUC** in predicting customer churn, giving the team a 30-day early warning system.
> 
> Finally, I surfaced all insights through a **6-page interactive BI dashboard** with full DAX specifications. The key result was discovering that heavy promotional discounts (>20% off) caused $142,000 in margin loss without driving repeat purchase retention, allowing us to recommend capping discounts at 15% and shifting 20% of paid ad budget into high-ROAS channels like Email and Organic Search."*

---

## 🛠️ 2. Top 10 Technical Interview Questions & Answers

### Q1: How did you handle data cleaning and missing values in Python?
**Answer**: I built a modular Python cleaning pipeline (`src/data_cleaning.py`). I identified 30 missing customer ages and imputed them using group medians based on `gender` and `customer_type` to avoid skewing overall age distributions. For invalid order items with negative quantities or prices, I logged and removed them, and then recalculated `revenue = quantity * unit_price * (1 - discount)` and `profit = revenue - cost` to ensure 100% mathematical integrity across downstream datasets.

### Q2: Can you explain how you used Window Functions in SQL for MoM Growth?
**Answer**: I used the `LAG()` window function over a monthly revenue CTE ordered by calendar month:
```sql
LAG(revenue, 1) OVER (ORDER BY month)
```
This allowed me to compare current month revenue against the preceding month and compute exact Month-over-Month growth percentage `((current - prior) / prior) * 100`.

### Q3: How did you define the RFM scores and customer segments?
**Answer**: I calculated Recency (days since last purchase), Frequency (total completed orders), and Monetary (total customer revenue). Using `pd.qcut` and percentiles, I assigned a 1 to 5 score for each metric. I then created a rule-based mapping into 10 distinct segments—such as **Champions** (R>=4, F>=4, M>=4), **At Risk** (R<=2, F>=3, M>=3), and **Hibernating** (R<=2, F<=2).

### Q4: How is Cohort Retention calculated in your pipeline?
**Answer**: I grouped customers by their first order date (acquisition month cohort). Then for every subsequent order, I calculated the month index difference `(order_year - cohort_year)*12 + (order_month - cohort_month)`. Dividing active users in month $N$ by initial cohort size in month 0 yields the cohort retention rate percentage.

### Q5: What is the formula used for Predictive CLV?
**Answer**: Predictive CLV was calculated as:
$$\text{Predictive CLV} = \text{AOV} \times \text{Annual Purchase Frequency} \times \text{Estimated Lifespan} \times \text{Profit Margin \%}$$
Active customers received an estimated 3-year lifespan projection while inactive customers were capped at 1.2 years.

### Q6: Why did you choose Gradient Boosting over Logistic Regression for Churn?
**Answer**: While Logistic Regression provided a fast baseline (ROC-AUC 0.812), Gradient Boosting captured non-linear interaction effects between purchase frequency, discount depth, and return rate, yielding a higher **ROC-AUC of 0.884** and a superior **Recall of 86.5%**.

### Q7: What is the business consequence of False Positives vs False Negatives in your churn model?
**Answer**: A **False Negative** (failing to predict a customer who actually churns) is far worse for the business, as we lose that customer's entire future lifetime value ($1,100+ average LTV). A **False Positive** (wrongly flagging a loyal customer as at-risk) merely costs us a minor promotional incentive (e.g., $15 credit). Therefore, I optimized the model for high **Recall**.

### Q8: How did you structure the Star Schema for Power BI / Data Modeling?
**Answer**: I created two central fact tables (`Fact_OrderItems` and `Fact_MarketingSpend`) surrounded by dimension tables (`Dim_Customers`, `Dim_Products`, `Dim_Orders`, `Dim_Date`). Relationships were built using 1-to-many single-direction filters from dimensions to facts.

### Q9: How did you reconcile data consistency between Python, SQL, and the Dashboard?
**Answer**: I built an automated Quality Assurance test script (`reports/quality_assurance.md`) that queried total revenue, total profit, order counts, and customer counts across Python Pandas, SQLite SQL queries, and the Dashboard to verify 0.00% variance.

### Q10: How did you calculate Customer Acquisition Cost (CAC) and ROAS?
**Answer**: CAC was calculated as `Total Campaign Spend / Total Converted Customers`. ROAS was calculated as `Total Channel Revenue / Total Channel Marketing Spend`.

---

## 💼 3. Top 10 Business & Strategic Questions & Answers

### Q1: Revenue increased by 15% but profit declined. What caused this?
**Answer**: In our product matrix analysis, we found that heavy promotional discounts (>20%) drove higher gross order volume, but reduced profit margins from 55% to 21%, resulting in overall profit margin compression.

### Q2: Which marketing channel should receive additional budget?
**Answer**: **Email Marketing** should receive priority budget allocation. It delivered a **6.80x ROAS** with an **$8.50 CAC**, whereas Social Media Ads had a low **2.10x ROAS** and a high **$45.10 CAC**.

### Q3: What action should management take on high-churn risk VIP customers?
**Answer**: For the **612 high-risk VIP customers** identified by our ML model, management should initiate an automated win-back campaign offering a personalized $25 store credit and concierge support before they reach 90 days of inactivity.

### Q4: How do you identify "Profit Bleeder" products?
**Answer**: By querying products with high unit sales volume (>500 units) but low profit margins (<15%). These SKUs generate high revenue but eat up warehouse and shipping logistics costs.

### Q5: What strategy do you recommend for heavy discount dependency?
**Answer**: Cap storewide promotional discounts at 15% and reserve targeted discounts exclusively for first-time buyer acquisition and VIP win-back campaigns.
