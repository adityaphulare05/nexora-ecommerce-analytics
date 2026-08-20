import os
import pandas as pd
import numpy as np

def run_cohort_analysis():
    base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    processed_dir = os.path.join(base_dir, "data", "processed")
    
    print("Executing Nexora Monthly Cohort Retention Analysis Engine...")
    
    df_orders = pd.read_csv(os.path.join(processed_dir, "orders_clean.csv"))
    df_items = pd.read_csv(os.path.join(processed_dir, "order_items_clean.csv"))
    
    # Filter completed orders
    df_valid = df_orders[df_orders["order_status"] != "Cancelled"].merge(df_items, on="order_id", how="inner")
    df_valid["order_date"] = pd.to_datetime(df_valid["order_date"])

    # 1. Identify First Order Month per Customer
    df_valid["order_month"] = df_valid["order_date"].dt.to_period("M")
    cust_first = df_valid.groupby("customer_id")["order_month"].min().reset_index()
    cust_first.columns = ["customer_id", "cohort_month"]

    df_cohort = df_valid.merge(cust_first, on="customer_id", how="left")

    # Calculate Month Index (0, 1, 2, ...)
    df_cohort["cohort_index"] = (df_cohort["order_month"].dt.year - df_cohort["cohort_month"].dt.year) * 12 + \
                                (df_cohort["order_month"].dt.month - df_cohort["cohort_month"].dt.month)

    # 2. Build Cohort User Counts & Retention Rates Matrix
    cohort_group = df_cohort.groupby(["cohort_month", "cohort_index"])
    cohort_users = cohort_group["customer_id"].nunique().unstack(fill_value=0)
    
    cohort_sizes = cohort_users.iloc[:, 0]
    retention_matrix = cohort_users.divide(cohort_sizes, axis=0).round(4)

    # 3. Build Cohort Revenue Matrix
    cohort_revenue = cohort_group["revenue"].sum().unstack(fill_value=0.0).round(2)

    # Export matrices
    cohort_users.to_csv(os.path.join(processed_dir, "cohort_user_counts.csv"))
    retention_matrix.to_csv(os.path.join(processed_dir, "cohort_retention_matrix.csv"))
    cohort_revenue.to_csv(os.path.join(processed_dir, "cohort_revenue_matrix.csv"))

    print("\n--- COHORT RETENTION RATE MATRIX (%) ---")
    print((retention_matrix.iloc[:, :7] * 100).round(1).to_string())

    print("\nCohort Retention Analysis completed! Exported CSVs to data/processed/")
    return retention_matrix

if __name__ == "__main__":
    run_cohort_analysis()
