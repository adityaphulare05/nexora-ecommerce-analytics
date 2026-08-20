import os
import pandas as pd
import numpy as np

def run_clv_analysis():
    base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    processed_dir = os.path.join(base_dir, "data", "processed")
    
    print("Executing Nexora Customer Lifetime Value (CLV) Engine...")

    df_cust = pd.read_csv(os.path.join(processed_dir, "customer_features.csv"))

    # Historical CLV
    df_cust["historical_clv_revenue"] = df_cust["customer_revenue"]
    df_cust["historical_clv_profit"] = df_cust["customer_profit"]

    # Predictive CLV Parameters
    # Convert tenure to years (minimum 0.25 years)
    tenure_years = np.maximum(df_cust["customer_tenure_days"] / 365.25, 0.25)
    purchase_freq_annual = df_cust["order_frequency"] / tenure_years
    
    # Assume 3-year future lifespan for active repeat buyers, 1-year for inactive
    active_mask = df_cust["days_since_last_order"] <= 90
    lifespan_years = np.where(active_mask, 3.0, 1.2)
    
    avg_margin = np.where(df_cust["customer_revenue"] > 0,
                          df_cust["customer_profit"] / df_cust["customer_revenue"],
                          0.35)

    df_cust["predictive_clv_revenue"] = (df_cust["average_order_value"] * purchase_freq_annual * lifespan_years).round(2)
    df_cust["predictive_clv_profit"] = (df_cust["predictive_clv_revenue"] * avg_margin).round(2)

    # CLV Tiers
    def assign_clv_tier(val):
        if val >= 2000:
            return "1. Very High Value"
        elif val >= 1000:
            return "2. High Value"
        elif val >= 400:
            return "3. Medium Value"
        else:
            return "4. Low Value"

    df_cust["clv_tier"] = df_cust["predictive_clv_revenue"].apply(assign_clv_tier)

    # CLV Summary by Tier
    clv_summary = df_cust.groupby("clv_tier").agg(
        customer_count=("customer_id", "count"),
        total_historical_revenue=("historical_clv_revenue", "sum"),
        total_predictive_clv=("predictive_clv_revenue", "sum"),
        avg_aov=("average_order_value", "mean"),
        avg_annual_freq=("order_frequency", "mean")
    ).reset_index()

    clv_summary["pct_customers"] = (clv_summary["customer_count"] / len(df_cust) * 100).round(2)
    clv_summary["pct_predictive_clv"] = (clv_summary["total_predictive_clv"] / df_cust["predictive_clv_revenue"].sum() * 100).round(2)

    # Export datasets
    df_cust.to_csv(os.path.join(processed_dir, "clv_customer_segments.csv"), index=False)
    clv_summary.to_csv(os.path.join(processed_dir, "clv_summary.csv"), index=False)

    print("\n--- CLV TIER DISTRIBUTION ---")
    print(clv_summary[["clv_tier", "customer_count", "pct_customers", "total_predictive_clv", "pct_predictive_clv"]].to_string(index=False))

    print("\nCLV Analysis complete! Saved to data/processed/")
    return clv_summary

if __name__ == "__main__":
    run_clv_analysis()
