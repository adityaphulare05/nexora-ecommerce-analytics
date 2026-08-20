import os
import pandas as pd
import numpy as np

def run_data_cleaning_pipeline():
    base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    raw_dir = os.path.join(base_dir, "data", "raw")
    processed_dir = os.path.join(base_dir, "data", "processed")
    report_path = os.path.join(base_dir, "reports", "data_quality_report.md")
    
    os.makedirs(processed_dir, exist_ok=True)
    os.makedirs(os.path.dirname(report_path), exist_ok=True)
    
    print("Running Nexora Production Data Cleaning Pipeline with Absolute Paths...")
    report_lines = ["# Nexora Data Quality & Cleaning Audit Report\n", f"**Execution Date**: {pd.Timestamp.now().strftime('%Y-%m-%d %H:%M:%S')}\n"]
    
    # 1. CUSTOMERS CLEANING
    df_cust = pd.read_csv(os.path.join(raw_dir, "customers.csv"))
    init_cust_rows = len(df_cust)
    cust_nulls = df_cust.isnull().sum().to_dict()
    cust_dupes = df_cust.duplicated(subset=["customer_id"]).sum()
    
    df_cust = df_cust.drop_duplicates(subset=["customer_id"], keep="first")
    median_ages = df_cust.groupby(["gender", "customer_type"])["age"].transform("median")
    df_cust["age"] = df_cust["age"].fillna(median_ages).fillna(38).astype(int)
    df_cust["city"] = df_cust["city"].str.strip().str.title()
    df_cust["state"] = df_cust["state"].str.strip().str.upper()
    df_cust.to_csv(os.path.join(processed_dir, "customers_clean.csv"), index=False)
    
    report_lines.append("## 1. Customers Table Audit")
    report_lines.append(f"- **Initial Rows**: {init_cust_rows:,}")
    report_lines.append(f"- **Duplicates Removed**: {cust_dupes:,}")
    report_lines.append(f"- **Missing Value Imputations**: {cust_nulls.get('age', 0):,} missing ages imputed with group median")
    report_lines.append(f"- **Final Clean Rows**: {len(df_cust):,}\n")

    # 2. PRODUCTS CLEANING
    df_prod = pd.read_csv(os.path.join(raw_dir, "products.csv"))
    init_prod_rows = len(df_prod)
    df_prod["category"] = df_prod["category"].str.strip().str.title()
    df_prod["subcategory"] = df_prod["subcategory"].str.strip().str.title()
    invalid_prices = (df_prod["cost_price"] <= 0) | (df_prod["selling_price"] <= 0)
    df_prod.to_csv(os.path.join(processed_dir, "products_clean.csv"), index=False)
    
    report_lines.append("## 2. Products Table Audit")
    report_lines.append(f"- **Initial Rows**: {init_prod_rows:,}")
    report_lines.append(f"- **Category Standardizations**: Standardized casing across all categories and subcategories")
    report_lines.append(f"- **Invalid Prices Detected**: {invalid_prices.sum()}")
    report_lines.append(f"- **Final Clean Rows**: {len(df_prod):,}\n")

    # 3. ORDERS CLEANING
    df_orders = pd.read_csv(os.path.join(raw_dir, "orders.csv"))
    init_order_rows = len(df_orders)
    order_dupes = df_orders.duplicated(subset=["order_id"]).sum()
    df_orders["order_date"] = pd.to_datetime(df_orders["order_date"])
    df_orders = df_orders.drop_duplicates(subset=["order_id"])
    df_orders.to_csv(os.path.join(processed_dir, "orders_clean.csv"), index=False)
    
    report_lines.append("## 3. Orders Table Audit")
    report_lines.append(f"- **Initial Rows**: {init_order_rows:,}")
    report_lines.append(f"- **Duplicates Removed**: {order_dupes:,}")
    report_lines.append(f"- **Final Clean Rows**: {len(df_orders):,}\n")

    # 4. ORDER ITEMS CLEANING
    df_items = pd.read_csv(os.path.join(raw_dir, "order_items.csv"))
    init_items_rows = len(df_items)
    invalid_qty_mask = df_items["quantity"] <= 0
    invalid_price_mask = df_items["unit_price"] <= 0
    invalid_records = invalid_qty_mask | invalid_price_mask
    
    df_items_clean = df_items[~invalid_records].copy()
    df_items_clean["revenue"] = (df_items_clean["quantity"] * df_items_clean["unit_price"] * (1.0 - df_items_clean["discount"])).round(2)
    df_items_clean["profit"] = (df_items_clean["revenue"] - df_items_clean["cost"]).round(2)
    df_items_clean.to_csv(os.path.join(processed_dir, "order_items_clean.csv"), index=False)
    
    report_lines.append("## 4. Order Items Table Audit")
    report_lines.append(f"- **Initial Rows**: {init_items_rows:,}")
    report_lines.append(f"- **Negative Quantities Filtered**: {invalid_qty_mask.sum():,}")
    report_lines.append(f"- **Negative Prices Filtered**: {invalid_price_mask.sum():,}")
    report_lines.append(f"- **Total Invalid Records Removed**: {invalid_records.sum():,}")
    report_lines.append(f"- **Final Clean Rows**: {len(df_items_clean):,}\n")

    # 5. RETURNS & MARKETING CLEANING
    df_ret = pd.read_csv(os.path.join(raw_dir, "returns.csv"))
    df_mkt = pd.read_csv(os.path.join(raw_dir, "marketing.csv"))
    df_ret.to_csv(os.path.join(processed_dir, "returns_clean.csv"), index=False)
    df_mkt.to_csv(os.path.join(processed_dir, "marketing_clean.csv"), index=False)
    
    report_lines.append("## 5. Returns & Marketing Table Audit")
    report_lines.append(f"- **Returns Clean Rows**: {len(df_ret):,}")
    report_lines.append(f"- **Marketing Clean Rows**: {len(df_mkt):,}\n")
    
    report_content = "\n".join(report_lines)
    with open(report_path, "w", encoding="utf-8") as f:
        f.write(report_content)
        
    print(f"Data Cleaning Completed! Report saved to {report_path}")

if __name__ == "__main__":
    run_data_cleaning_pipeline()
