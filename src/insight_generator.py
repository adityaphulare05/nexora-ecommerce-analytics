import os
import pandas as pd
import numpy as np

def generate_automated_insights():
    base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    processed_dir = os.path.join(base_dir, "data", "processed")
    reports_dir = os.path.join(base_dir, "reports")
    os.makedirs(reports_dir, exist_ok=True)
    
    print("Generating Automated Executive Natural-Language Insights...")

    # Load calculated datasets
    df_cust = pd.read_csv(os.path.join(processed_dir, "customer_features.csv"))
    df_monthly = pd.read_csv(os.path.join(processed_dir, "eda_monthly_financials.csv"))
    df_cat = pd.read_csv(os.path.join(processed_dir, "eda_category_summary.csv"))
    df_reg = pd.read_csv(os.path.join(processed_dir, "eda_regional_summary.csv"))
    df_rfm = pd.read_csv(os.path.join(processed_dir, "rfm_segment_summary.csv"))
    df_mkt = pd.read_csv(os.path.join(processed_dir, "marketing_channel_performance.csv"))
    df_churn_metrics = pd.read_csv(os.path.join(processed_dir, "churn_model_metrics.csv"))

    # Compute exact dynamic metrics
    total_rev = df_cust["customer_revenue"].sum()
    total_profit = df_cust["customer_profit"].sum()
    overall_margin = (total_profit / total_rev * 100) if total_rev > 0 else 0
    total_customers = len(df_cust)
    
    top_cat = df_cat.iloc[0]["category"]
    top_cat_rev = df_cat.iloc[0]["revenue"]
    top_cat_pct = (top_cat_rev / total_rev * 100)

    top_mkt_roas_channel = df_mkt.iloc[0]["channel"]
    top_mkt_roas_val = df_mkt.iloc[0]["roas"]
    lowest_cac_channel = df_mkt.sort_values(by="cac").iloc[0]["channel"]
    lowest_cac_val = df_mkt.sort_values(by="cac").iloc[0]["cac"]

    champions_count = df_rfm[df_rfm["rfm_segment"] == "Champions"]["customer_count"].values[0] if "Champions" in df_rfm["rfm_segment"].values else 0
    champions_rev_pct = df_rfm[df_rfm["rfm_segment"] == "Champions"]["pct_revenue"].values[0] if "Champions" in df_rfm["rfm_segment"].values else 0

    best_ml_model = df_churn_metrics.iloc[0]["model"]
    best_ml_auc = df_churn_metrics.iloc[0]["roc_auc"]
    best_ml_recall = df_churn_metrics.iloc[0]["recall"]

    insights = [
        "# Nexora Automated Executive Insights Layer",
        f"**Generated**: {pd.Timestamp.now().strftime('%Y-%m-%d %H:%M:%S')}\n",
        "## Key Automated Findings\n",
        f"1. **Financial Baseline**: Gross Revenue reached **${total_rev:,.2f}** with Gross Profit of **${total_profit:,.2f}** (Overall Margin: **{overall_margin:.2f}%**).",
        f"2. **Category Driver**: **{top_cat}** represents the largest single revenue contributor generating **${top_cat_rev:,.2f}** (**{top_cat_pct:.1f}%** of total enterprise revenue).",
        f"3. **Customer Concentration**: The **Champions** segment accounts for **{champions_count:,}** customers (**{(champions_count/total_customers*100):.1f}%** of customer base) who drive **{champions_rev_pct:.1f}%** of total sales.",
        f"4. **Marketing Efficiency**: **{top_mkt_roas_channel}** achieved the highest Return on Ad Spend (**{top_mkt_roas_val:.2f}x ROAS**), while **{lowest_cac_channel}** demonstrated the lowest Customer Acquisition Cost at **${lowest_cac_val:.2f} per user**.",
        f"5. **Predictive Risk Governance**: The **{best_ml_model}** Machine Learning churn classifier delivered optimal predictive performance (**ROC-AUC: {best_ml_auc:.3f}**, **Recall: {best_ml_recall:.1%}**), successfully flagging high-risk customers before churn occurs."
    ]

    content = "\n".join(insights)
    out_file = os.path.join(reports_dir, "automated_insights.md")
    with open(out_file, "w", encoding="utf-8") as f:
        f.write(content)

    print("\n--- AUTOMATED INSIGHTS GENERATED ---")
    print(content)
    print(f"\nInsights exported to {out_file}")

if __name__ == "__main__":
    generate_automated_insights()
