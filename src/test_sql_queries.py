import os
import sqlite3

def run_sql_tests(db_path="nexora.db", views_path="sql/views.sql", queries_path="sql/business_queries.sql"):
    print("Testing SQL Analytical Views and 30 Business Queries against nexora.db...")
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    # 1. Execute Views
    with open(views_path, "r", encoding="utf-8") as f:
        views_sql = f.read()
    cursor.executescript(views_sql)
    conn.commit()
    print("SQL Views created successfully!")

    # 2. Execute 30 Business Queries
    with open(queries_path, "r", encoding="utf-8") as f:
        queries_raw = f.read()

    # Split by semicolon to get individual queries
    queries = [q.strip() for q in queries_raw.split(";") if q.strip() and not q.strip().startswith("-- NEXORA")]

    print(f"Loaded {len(queries)} individual SQL queries for testing.")
    success_count = 0

    for idx, q in enumerate(queries, 1):
        try:
            cursor.execute(q)
            rows = cursor.fetchall()
            print(f"Query Q{idx:02d}: PASS ({len(rows):,} rows returned)")
            success_count += 1
        except Exception as e:
            print(f"Query Q{idx:02d}: ERROR -> {e}")

    conn.close()
    print(f"\nSQL Test Summary: {success_count}/{len(queries)} Queries Executed Cleanly!")
    return success_count == len(queries)

if __name__ == "__main__":
    run_sql_tests()
