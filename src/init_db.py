import os
import sqlite3
import pandas as pd

def init_database(db_path="nexora.db", schema_path="sql/schema.sql", raw_data_dir="data/raw"):
    print(f"Initializing SQLite Database at: {db_path}")
    
    # Remove existing database if present
    if os.path.exists(db_path):
        os.remove(db_path)

    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    # Enable Foreign Key enforcement
    cursor.execute("PRAGMA foreign_keys = ON;")

    # Execute Schema SQL
    with open(schema_path, "r", encoding="utf-8") as f:
        schema_sql = f.read()
    
    cursor.executescript(schema_sql)
    conn.commit()
    print("Schema created successfully!")

    # Populate raw data
    files = [
        ("customers.csv", "customers"),
        ("products.csv", "products"),
        ("marketing.csv", "marketing"),
        ("orders.csv", "orders"),
        ("order_items.csv", "order_items"),
        ("returns.csv", "returns")
    ]

    for fname, tbl in files:
        csv_path = os.path.join(raw_data_dir, fname)
        if os.path.exists(csv_path):
            df = pd.read_csv(csv_path)
            # Remove dirty records that violate strict DB type/constraint checks for raw import
            # (Clean records will be handled in Phase 4 pipeline)
            if tbl == "customers":
                # Drop duplicate PKs for raw DB load if present
                df = df.drop_duplicates(subset=["customer_id"])
            elif tbl == "order_items":
                df = df[(df["quantity"] > 0) & (df["unit_price"] >= 0)]
                df = df.drop_duplicates(subset=["order_id", "product_id"])

            df.to_sql(tbl, conn, if_exists="append", index=False)
            print(f"Loaded {len(df):,} rows into '{tbl}' table.")
        else:
            print(f"Warning: {csv_path} not found.")

    conn.commit()

    # Query Table Counts
    print("\n--- DATABASE VERIFICATION ---")
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
    tables = [r[0] for r in cursor.fetchall()]
    for t in tables:
        cursor.execute(f"SELECT COUNT(*) FROM {t};")
        cnt = cursor.fetchone()[0]
        print(f"Table '{t}': {cnt:,} rows")

    conn.close()
    print("Database initialization complete!")

if __name__ == "__main__":
    init_database()
