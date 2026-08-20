import os
import pandas as pd

def check():
    raw_dir = "data/raw"
    files = ["customers.csv", "products.csv", "orders.csv", "order_items.csv", "returns.csv", "marketing.csv"]
    print("--- DATASET VERIFICATION REPORT ---")
    for f in files:
        p = os.path.join(raw_dir, f)
        if os.path.exists(p):
            df = pd.read_csv(p)
            print(f"{f}: {len(df):,} rows | {len(df.columns)} columns")
            print(f"   Columns: {list(df.columns)}")
        else:
            print(f"MISSING FILE: {f}")

if __name__ == "__main__":
    check()
