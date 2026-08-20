import os
import pandas as pd
import numpy as np

def run_rfm_segmentation():
    base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    processed_dir = os.path.join(base_dir, "data", "processed")
    
    print("Executing Nexora RFM Customer Segmentation Engine...")
    
    df_cust = pd.read_csv(os.path.join(processed_dir, "customer_features.csv"))

    # RFM Scoring logic
    # Recency: Lower days is BETTER -> Score 5 is lowest days
    df_cust["R_score"] = pd.qcut(df_cust["days_since_last_order"], q=5, labels=[5, 4, 3, 2, 1], duplicates="drop").astype(int)
    
    # Frequency & Monetary: Higher is BETTER -> Score 5 is highest count/spend
    df_cust["F_score"] = pd.qcut(df_cust["order_frequency"].rank(method="first"), q=5, labels=[1, 2, 3, 4, 5]).astype(int)
    df_cust["M_score"] = pd.qcut(df_cust["customer_revenue"].rank(method="first"), q=5, labels=[1, 2, 3, 4, 5]).astype(int)

    df_cust["rfm_cell"] = df_cust["R_score"].astype(str) + df_cust["F_score"].astype(str) + df_cust["M_score"].astype(str)
    df_cust["rfm_score_sum"] = df_cust["R_score"] + df_cust["F_score"] + df_cust["M_score"]

    # Rule-based Mapping to 10 Business Segments
    def map_rfm_segment(row):
        r, f, m = row["R_score"], row["F_score"], row["M_score"]
        
        if r >= 4 and f >= 4 and m >= 4:
            return "Champions"
        elif f >= 3 and m >= 3:
            return "Loyal Customers"
        elif r >= 4 and f >= 2:
            return "Potential Loyalists"
        elif r >= 4 and f == 1:
            return "New Customers"
        elif r == 3 and f == 1:
            return "Promising"
        elif r == 3 and f in [2, 3]:
            return "Need Attention"
        elif r <= 2 and f >= 3 and m >= 3:
            return "Cannot Lose Them"
        elif r <= 2 and f >= 2:
            return "At Risk"
        elif r <= 2 and f == 1 and m >= 2:
            return "Hibernating"
        else:
            return "Lost"

    df_cust["rfm_segment"] = df_cust.apply(map_rfm_segment, axis=1)

    # Segment Level Summaries
    segment_summary = df_cust.groupby("rfm_segment").agg(
        customer_count=("customer_id", "count"),
        total_revenue=("customer_revenue", "sum"),
        total_profit=("customer_profit", "sum"),
        avg_aov=("average_order_value", "mean"),
        avg_frequency=("order_frequency", "mean"),
        avg_recency_days=("days_since_last_order", "mean")
    ).reset_index()

    segment_summary["pct_customers"] = (segment_summary["customer_count"] / len(df_cust) * 100).round(2)
    segment_summary["pct_revenue"] = (segment_summary["total_revenue"] / df_cust["customer_revenue"].sum() * 100).round(2)
    segment_summary["avg_margin_pct"] = (segment_summary["total_profit"] / segment_summary["total_revenue"] * 100).round(2)

    segment_summary = segment_summary.sort_values(by="total_revenue", ascending=False)

    # Export clean datasets
    df_cust.to_csv(os.path.join(processed_dir, "rfm_customer_segments.csv"), index=False)
    segment_summary.to_csv(os.path.join(processed_dir, "rfm_segment_summary.csv"), index=False)

    print("\n--- RFM SEGMENTATION SUMMARY ---")
    print(segment_summary[["rfm_segment", "customer_count", "pct_customers", "total_revenue", "pct_revenue", "avg_aov"]].to_string(index=False))
    
    print(f"\nRFM Segmentation complete! Datasets saved to data/processed/")
    return segment_summary

if __name__ == "__main__":
    run_rfm_segmentation()
