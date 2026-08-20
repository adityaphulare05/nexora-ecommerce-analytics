import os
import pandas as pd
import numpy as np

def build_feature_engineering_pipeline():
    base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    processed_dir = os.path.join(base_dir, "data", "processed")
    
    print("Executing Nexora Feature Engineering Pipeline...")

    # Load Clean Datasets
    df_cust = pd.read_csv(os.path.join(processed_dir, "customers_clean.csv"))
    df_prod = pd.read_csv(os.path.join(processed_dir, "products_clean.csv"))
    df_orders = pd.read_csv(os.path.join(processed_dir, "orders_clean.csv"))
    df_items = pd.read_csv(os.path.join(processed_dir, "order_items_clean.csv"))
    df_returns = pd.read_csv(os.path.join(processed_dir, "returns_clean.csv"))

    # Convert dates
    df_cust["signup_date"] = pd.to_datetime(df_cust["signup_date"])
    df_orders["order_date"] = pd.to_datetime(df_orders["order_date"])

    # Reference Date for Recency (Latest order date in dataset)
    snapshot_date = df_orders["order_date"].max()

    # 1. ORDER-LEVEL FEATURES
    # Join items with products for category info
    items_prod = df_items.merge(df_prod[["product_id", "category", "subcategory"]], on="product_id", how="left")
    
    order_agg = items_prod.groupby("order_id").agg(
        total_items=("quantity", "sum"),
        cogs=("cost", "sum"),
        revenue=("revenue", "sum"),
        profit=("profit", "sum"),
        avg_discount=("discount", "mean")
    ).reset_index()

    order_agg["profit_margin"] = np.where(order_agg["revenue"] > 0, (order_agg["profit"] / order_agg["revenue"]).round(4), 0.0)

    df_order_features = df_orders.merge(order_agg, on="order_id", how="left")
    df_order_features["total_items"] = df_order_features["total_items"].fillna(0).astype(int)
    df_order_features["cogs"] = df_order_features["cogs"].fillna(0.0)
    df_order_features["revenue"] = df_order_features["revenue"].fillna(0.0)
    df_order_features["profit"] = df_order_features["profit"].fillna(0.0)

    df_order_features.to_csv(os.path.join(processed_dir, "order_features.csv"), index=False)
    print(f"Generated order_features.csv: {len(df_order_features):,} records")

    # 2. CUSTOMER-LEVEL FEATURES
    # Filter for non-cancelled orders for customer financial KPIs
    valid_orders = df_orders[df_orders["order_status"] != "Cancelled"].copy()
    valid_items = df_items.merge(valid_orders[["order_id", "customer_id", "order_date"]], on="order_id", how="inner")
    valid_items = valid_items.merge(df_prod[["product_id", "category"]], on="product_id", how="left")

    cust_order_summary = valid_orders.groupby("customer_id").agg(
        first_order_date=("order_date", "min"),
        last_order_date=("order_date", "max"),
        order_frequency=("order_id", "nunique")
    ).reset_index()

    cust_fin_summary = valid_items.groupby("customer_id").agg(
        customer_revenue=("revenue", "sum"),
        customer_cogs=("cost", "sum"),
        customer_profit=("profit", "sum"),
        total_items_bought=("quantity", "sum"),
        category_count=("category", "nunique")
    ).reset_index()

    # Calculate returns per customer
    ret_merged = df_returns.merge(df_orders[["order_id", "customer_id"]], on="order_id", how="left")
    cust_returns = ret_merged.groupby("customer_id").agg(total_returns=("return_id", "count")).reset_index()

    # Merge customer features
    df_cust_features = df_cust.merge(cust_order_summary, on="customer_id", how="left")
    df_cust_features = df_cust_features.merge(cust_fin_summary, on="customer_id", how="left")
    df_cust_features = df_cust_features.merge(cust_returns, on="customer_id", how="left")

    # Fill NaNs for customers with 0 orders
    df_cust_features["order_frequency"] = df_cust_features["order_frequency"].fillna(0).astype(int)
    df_cust_features["customer_revenue"] = df_cust_features["customer_revenue"].fillna(0.0).round(2)
    df_cust_features["customer_cogs"] = df_cust_features["customer_cogs"].fillna(0.0).round(2)
    df_cust_features["customer_profit"] = df_cust_features["customer_profit"].fillna(0.0).round(2)
    df_cust_features["total_items_bought"] = df_cust_features["total_items_bought"].fillna(0).astype(int)
    df_cust_features["total_returns"] = df_cust_features["total_returns"].fillna(0).astype(int)
    df_cust_features["category_count"] = df_cust_features["category_count"].fillna(0).astype(int)

    # Calculate Derived R-F-M & Analytical Features
    df_cust_features["last_order_date"] = pd.to_datetime(df_cust_features["last_order_date"])
    df_cust_features["days_since_last_order"] = (snapshot_date - df_cust_features["last_order_date"]).dt.days.fillna(999).astype(int)
    
    df_cust_features["customer_tenure_days"] = (snapshot_date - df_cust_features["signup_date"]).dt.days
    df_cust_features["average_order_value"] = np.where(df_cust_features["order_frequency"] > 0,
                                                       (df_cust_features["customer_revenue"] / df_cust_features["order_frequency"]).round(2),
                                                       0.0)
    
    df_cust_features["profit_margin"] = np.where(df_cust_features["customer_revenue"] > 0,
                                                  (df_cust_features["customer_profit"] / df_cust_features["customer_revenue"]).round(4),
                                                  0.0)

    df_cust_features["return_rate"] = np.where(df_cust_features["total_items_bought"] > 0,
                                                (df_cust_features["total_returns"] / df_cust_features["total_items_bought"]).round(4),
                                                0.0)

    df_cust_features["average_days_between_orders"] = np.where(df_cust_features["order_frequency"] > 1,
                                                                 (df_cust_features["customer_tenure_days"] / (df_cust_features["order_frequency"] - 1)).round(1),
                                                                 df_cust_features["customer_tenure_days"])

    # Save to processed CSV
    df_cust_features.to_csv(os.path.join(processed_dir, "customer_features.csv"), index=False)
    print(f"Generated customer_features.csv: {len(df_cust_features):,} customer profiles")

    print("Feature Engineering completed successfully!")

if __name__ == "__main__":
    build_feature_engineering_pipeline()
