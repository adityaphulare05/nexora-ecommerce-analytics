import os
import pandas as pd
import numpy as np

def run_eda():
    base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    processed_dir = os.path.join(base_dir, "data", "processed")
    
    df_orders = pd.read_csv(os.path.join(processed_dir, "order_features.csv"))
    df_cust = pd.read_csv(os.path.join(processed_dir, "customer_features.csv"))
    df_items = pd.read_csv(os.path.join(processed_dir, "order_items_clean.csv"))
    df_prod = pd.read_csv(os.path.join(processed_dir, "products_clean.csv"))
    df_mkt = pd.read_csv(os.path.join(processed_dir, "marketing_clean.csv"))

    print("=== NEXORA EXPLORATORY DATA ANALYSIS (EDA) SUMMARY ===")

    # 1. Financial Performance
    df_orders["order_date"] = pd.to_datetime(df_orders["order_date"])
    df_orders["year_month"] = df_orders["order_date"].dt.to_period("M").astype(str)

    monthly_financials = df_orders[df_orders["order_status"] != "Cancelled"].groupby("year_month").agg(
        total_orders=("order_id", "count"),
        gross_revenue=("revenue", "sum"),
        cogs=("cogs", "sum"),
        gross_profit=("profit", "sum")
    ).reset_index()

    monthly_financials["profit_margin"] = (monthly_financials["gross_profit"] / monthly_financials["gross_revenue"]).round(4)
    monthly_financials["aov"] = (monthly_financials["gross_revenue"] / monthly_financials["total_orders"]).round(2)

    total_rev = monthly_financials["gross_revenue"].sum()
    total_profit = monthly_financials["gross_profit"].sum()
    overall_margin = total_profit / total_rev
    overall_aov = total_rev / monthly_financials["total_orders"].sum()

    print(f"Overall Revenue: ${total_rev:,.2f}")
    print(f"Overall Gross Profit: ${total_profit:,.2f}")
    print(f"Overall Profit Margin: {overall_margin:.2%}")
    print(f"Overall Average Order Value (AOV): ${overall_aov:.2f}")

    # 2. Product Performance
    items_prod = df_items.merge(df_prod, on="product_id", how="left")
    cat_summary = items_prod.groupby("category").agg(
        units_sold=("quantity", "sum"),
        revenue=("revenue", "sum"),
        profit=("profit", "sum")
    ).reset_index()
    cat_summary["margin_pct"] = (cat_summary["profit"] / cat_summary["revenue"]).round(4)
    cat_summary = cat_summary.sort_values(by="revenue", ascending=False)

    print("\n--- Revenue & Profit by Product Category ---")
    print(cat_summary.to_string(index=False))

    # 3. Regional Breakdown
    reg_summary = df_cust.groupby("region").agg(
        customers=("customer_id", "count"),
        total_revenue=("customer_revenue", "sum"),
        total_profit=("customer_profit", "sum"),
        avg_retention_days=("customer_tenure_days", "mean")
    ).reset_index().sort_values(by="total_revenue", ascending=False)

    print("\n--- Customer Performance by Geography ---")
    print(reg_summary.to_string(index=False))

    # Save summary tables to data/processed for notebook & downstream analytics
    monthly_financials.to_csv(os.path.join(processed_dir, "eda_monthly_financials.csv"), index=False)
    cat_summary.to_csv(os.path.join(processed_dir, "eda_category_summary.csv"), index=False)
    reg_summary.to_csv(os.path.join(processed_dir, "eda_regional_summary.csv"), index=False)

    print("\nEDA Summary Exported to data/processed!")

if __name__ == "__main__":
    run_eda()
