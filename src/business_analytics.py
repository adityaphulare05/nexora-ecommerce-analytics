import os
import pandas as pd
import numpy as np

def run_business_analytics():
    base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    processed_dir = os.path.join(base_dir, "data", "processed")
    
    print("Executing Marketing, Product Profitability & Discount Analytics Pipeline...")

    df_cust = pd.read_csv(os.path.join(processed_dir, "customer_features.csv"))
    df_items = pd.read_csv(os.path.join(processed_dir, "order_items_clean.csv"))
    df_prod = pd.read_csv(os.path.join(processed_dir, "products_clean.csv"))
    df_mkt = pd.read_csv(os.path.join(processed_dir, "marketing_clean.csv"))
    df_orders = pd.read_csv(os.path.join(processed_dir, "orders_clean.csv"))

    # 1. PHASE 14: MARKETING ANALYTICS
    mkt_summary = df_mkt.groupby("channel").agg(
        total_spend=("spend", "sum"),
        total_impressions=("impressions", "sum"),
        total_clicks=("clicks", "sum"),
        total_conversions=("conversions", "sum")
    ).reset_index()

    mkt_summary["ctr"] = (mkt_summary["total_clicks"] / mkt_summary["total_impressions"] * 100).round(2)
    mkt_summary["conversion_rate"] = (mkt_summary["total_conversions"] / mkt_summary["total_clicks"] * 100).round(2)
    mkt_summary["cac"] = (mkt_summary["total_spend"] / mkt_summary["total_conversions"]).round(2)

    cust_channel = df_cust.groupby("acquisition_channel").agg(
        acquired_customers=("customer_id", "count"),
        total_channel_revenue=("customer_revenue", "sum"),
        total_channel_profit=("customer_profit", "sum")
    ).reset_index()

    df_marketing_analytics = mkt_summary.merge(cust_channel, left_on="channel", right_on="acquisition_channel", how="left").drop(columns=["acquisition_channel"])
    df_marketing_analytics["roas"] = (df_marketing_analytics["total_channel_revenue"] / df_marketing_analytics["total_spend"]).round(2)
    df_marketing_analytics["net_roi_pct"] = ((df_marketing_analytics["total_channel_profit"] - df_marketing_analytics["total_spend"]) / df_marketing_analytics["total_spend"] * 100).round(2)
    df_marketing_analytics = df_marketing_analytics.sort_values(by="roas", ascending=False)

    df_marketing_analytics.to_csv(os.path.join(processed_dir, "marketing_channel_performance.csv"), index=False)
    print("\n--- MARKETING CHANNEL ROAS & CAC PERFORMANCE ---")
    print(df_marketing_analytics[["channel", "total_spend", "acquired_customers", "cac", "total_channel_revenue", "roas", "net_roi_pct"]].to_string(index=False))

    # 2. PHASE 15: PRODUCT PROFITABILITY 2X2 MATRIX
    valid_items = df_items.merge(df_orders[["order_id", "order_status"]], on="order_id", how="inner")
    valid_items = valid_items[valid_items["order_status"] != "Cancelled"]

    prod_perf = valid_items.groupby("product_id").agg(
        units_sold=("quantity", "sum"),
        total_revenue=("revenue", "sum"),
        total_profit=("profit", "sum")
    ).reset_index()

    prod_perf = prod_perf.merge(df_prod, on="product_id", how="left")
    prod_perf["margin_pct"] = np.where(prod_perf["total_revenue"] > 0, (prod_perf["total_profit"] / prod_perf["total_revenue"] * 100).round(2), 0.0)

    med_rev = prod_perf["total_revenue"].median()
    med_margin = prod_perf["margin_pct"].median()

    def classify_product_matrix(row):
        rev_high = row["total_revenue"] >= med_rev
        margin_high = row["margin_pct"] >= med_margin
        
        if rev_high and margin_high:
            return "Star (High Rev / High Margin)"
        elif rev_high and not margin_high:
            return "Volume Driver (High Rev / Low Margin)"
        elif not rev_high and margin_high:
            return "Cash Cow (Low Rev / High Margin)"
        else:
            return "Problem Child (Low Rev / Low Margin)"

    prod_perf["matrix_quadrant"] = prod_perf.apply(classify_product_matrix, axis=1)
    
    prod_matrix_summary = prod_perf.groupby("matrix_quadrant").agg(
        sku_count=("product_id", "count"),
        quadrant_revenue=("total_revenue", "sum"),
        quadrant_profit=("total_profit", "sum"),
        avg_margin_pct=("margin_pct", "mean")
    ).reset_index()

    prod_perf.to_csv(os.path.join(processed_dir, "product_profitability_matrix.csv"), index=False)
    prod_matrix_summary.to_csv(os.path.join(processed_dir, "product_matrix_summary.csv"), index=False)

    print("\n--- PRODUCT PROFITABILITY 2X2 MATRIX ---")
    print(prod_matrix_summary.to_string(index=False))

    # 3. PHASE 16: DISCOUNT IMPACT & MARGIN ANALYSIS
    items_with_disc = df_items.copy()
    items_with_disc["discount_bracket"] = pd.cut(
        items_with_disc["discount"],
        bins=[-0.01, 0.0, 0.10, 0.20, 1.0],
        labels=["0% (Full Price)", "1% - 10%", "11% - 20%", "> 20% Heavy Discount"]
    )

    discount_analysis = items_with_disc.groupby("discount_bracket").agg(
        total_items_sold=("quantity", "sum"),
        gross_revenue=("revenue", "sum"),
        gross_profit=("profit", "sum"),
        avg_discount=("discount", "mean")
    ).reset_index()

    discount_analysis["profit_margin_pct"] = (discount_analysis["gross_profit"] / discount_analysis["gross_revenue"] * 100).round(2)
    discount_analysis.to_csv(os.path.join(processed_dir, "discount_impact_analysis.csv"), index=False)

    print("\n--- DISCOUNT IMPACT ON MARGINS ---")
    print(discount_analysis.to_string(index=False))

    print("\nBusiness Analytics Pipeline completed!")

if __name__ == "__main__":
    run_business_analytics()
