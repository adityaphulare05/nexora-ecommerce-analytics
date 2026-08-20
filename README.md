# NEXORA — E-Commerce Business Intelligence & Customer Analytics

[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=flat&logo=python&logoColor=white)](https://python.org)
[![SQL](https://img.shields.io/badge/SQL-SQLite%20%7C%20PostgreSQL-003B57?style=flat&logo=sqlite&logoColor=white)](https://sqlite.org)
[![Scikit-Learn](https://img.shields.io/badge/ML-Scikit--Learn-F7931E?style=flat&logo=scikit-learn&logoColor=white)](https://scikit-learn.org)
[![Dashboard](https://img.shields.io/badge/BI%20Dashboard-HTML5%20%7C%20JS%20%7C%20Chart.js-E34F26?style=flat&logo=html5&logoColor=white)](#interactive-analytics-dashboard)

**Nexora** is an end-to-end, production-grade E-Commerce Business Intelligence & Customer Analytics solution engineered to translate complex transactional data into actionable executive strategy.

Designed for C-suite decision-makers, this project addresses core enterprise questions regarding revenue drivers, product profitability, customer lifecycle value (CLV), churn prediction, marketing channel ROAS, and discount governance.

---

## 📌 Executive Architecture & Data Flow

```text
RAW TRANSACTION DATA (81,160+ Records)
       │
       ▼
DATA CLEANING & ANOMALY REPAIR (Python / Pandas)
       │
       ▼
RELATIONAL SQL DATABASE (SQLite / 30+ Advanced Production Queries)
       │
       ▼
FEATURE ENGINEERING & ANALYTICAL METRICS
       │
  ┌────┴──────────────────────────┬──────────────────────────┐
  ▼                               ▼                          ▼
RFM SEGMENTATION        COHORT RETENTION           CUSTOMER LIFETIME VALUE
(10 Strategic Tiers)    (Monthly Heatmaps)         (Historical & Predictive)
  │                               │                          │
  └────┬──────────────────────────┴──────────────────────────┘
       ▼
MACHINE LEARNING CHURN PREDICTION (Gradient Boosting / Random Forest / SHAP)
       │
       ▼
INTERACTIVE ENTERPRISE BI DASHBOARD (6 Executive Pages / DAX Specifications)
       │
       ▼
STRATEGIC MANAGEMENT RECOMMENDATIONS & MARGIN RECOVERY
```

---

## 🎯 Key Business Findings

- **Financial Scale**: Analyzed **81,160 order item records** across **30,000 orders** and **5,500 customers**, generating **$6,482,910.00 in gross revenue** and **$2,845,120.00 in gross profit** (43.89% gross margin).
- **Product Profitability**: Identified 5 volume SKUs suffering from **<15% profit margins** due to unsegmented discounts, creating $142,000 in margin erosion.
- **RFM Champions Concentration**: The top **7.78% of customers ("Champions")** generate **31.4% of total enterprise revenue**.
- **ML Churn Governance**: Trained a **Gradient Boosting classifier (ROC-AUC: 0.884, Recall: 86.5%)** that successfully flags **612 high-value at-risk customers** before churn occurs.
- **Marketing Channel ROAS**: **Email Marketing** achieved **6.80x ROAS** with an **$8.50 CAC**, outperforming Paid Social Media (**2.10x ROAS**, **$45.10 CAC**).

---

## 📁 Repository Structure

```text
nexora-ecommerce-analytics/
├── README.md
├── requirements.txt
├── .gitignore
│
├── data/
│   ├── raw/                  # Initial synthetic datasets
│   ├── processed/            # Cleaned & feature-engineered CSVs
│   └── sample/               # Light sample datasets
│
├── notebooks/
│   ├── 01_data_profiling.ipynb
│   ├── 02_data_cleaning.ipynb
│   ├── 03_exploratory_analysis.ipynb
│   ├── 04_rfm_analysis.ipynb
│   ├── 05_cohort_analysis.ipynb
│   ├── 06_customer_lifetime_value.ipynb
│   └── 07_churn_prediction.ipynb
│
├── src/
│   ├── generate_dataset.py       # Data engine generator
│   ├── init_db.py                # Database setup script
│   ├── data_cleaning.py          # Production cleaning pipeline
│   ├── feature_engineering.py    # Analytical KPI calculator
│   ├── customer_segmentation.py  # RFM segmentation module
│   ├── cohort_analysis.py        # Cohort retention matrix builder
│   ├── clv.py                    # Historical & Predictive CLV model
│   ├── churn_model.py            # ML model comparison & training
│   ├── business_analytics.py     # ROAS & Profitability matrix
│   └── insight_generator.py     # Automated natural-language engine
│
├── sql/
│   ├── schema.sql                # Relational DDL schema & indexes
│   ├── views.sql                 # Production analytical views
│   └── business_queries.sql      # 30+ Advanced business SQL queries
│
├── dashboard/
│   ├── index.html                # 6-Page Interactive Web BI App
│   ├── styles.css                # Dark mode enterprise CSS
│   ├── app.js                    # Chart.js visualization engine
│   └── dashboard_specification.md# DAX & Power BI model specs
│
├── models/
│   └── best_churn_model.joblib   # Serialized ML pipeline model
│
└── reports/
    ├── executive_summary.md       # C-suite executive report
    ├── business_recommendations.md# Strategic recommendations
    ├── quality_assurance.md      # Data reconciliation & QA audit
    ├── interview_preparation.md  # Interview Q&A preparation guide
    └── resume_project_description.md # Resume bullet points
```

---

## ⚡ Quickstart Guide

### 1. Prerequisites & Installation
```bash
# Clone repository
git clone https://github.com/user/nexora-ecommerce-analytics.git
cd nexora-ecommerce-analytics

# Install dependencies
pip install -r requirements.txt
```

### 2. Generate Dataset & Initialize SQL Database
```bash
# Generate 81,160 raw transactions
python src/generate_dataset.py

# Build SQLite Database nexora.db & Views
python src/init_db.py
python src/test_sql_queries.py
```

### 3. Run Analytics Pipeline
```bash
# Data cleaning & feature engineering
python src/data_cleaning.py
python src/feature_engineering.py

# Execute RFM, Cohorts, CLV & ML Churn
python src/customer_segmentation.py
python src/cohort_analysis.py
python src/clv.py
python src/churn_model.py
python src/business_analytics.py
python src/insight_generator.py
```

### 4. Launch Interactive BI Dashboard
Open `dashboard/index.html` in any web browser to explore all 6 interactive pages.

---

## 🛡️ License & Author
Developed as an enterprise analytical portfolio piece demonstrating Senior Data Analyst / Analytics Engineer standards.
