-- NEXORA ADVANCED BUSINESS SQL QUERIES
-- Production Analytics Suite (30 Business Queries)

-- Q1: Monthly Revenue & Order Volume
SELECT 
    strftime('%Y-%m', order_date) AS month,
    COUNT(DISTINCT order_id) AS total_orders,
    ROUND(SUM(revenue), 2) AS monthly_revenue
FROM vw_order_details
WHERE order_status != 'Cancelled'
GROUP BY month
ORDER BY month;

-- Q2: Monthly Gross Profit & Profit Margin %
SELECT 
    strftime('%Y-%m', order_date) AS month,
    ROUND(SUM(item_revenue), 2) AS revenue,
    ROUND(SUM(item_profit), 2) AS profit,
    ROUND(SUM(item_profit) * 100.0 / NULLIF(SUM(item_revenue), 0), 2) AS margin_percentage
FROM vw_order_details
WHERE order_status != 'Cancelled'
GROUP BY month
ORDER BY month;

-- Q3: Month-over-Month (MoM) Revenue Growth Rate (LAG Window Function)
WITH monthly_rev AS (
    SELECT 
        strftime('%Y-%m', order_date) AS month,
        SUM(item_revenue) AS revenue
    FROM vw_order_details
    WHERE order_status != 'Cancelled'
    GROUP BY month
)
SELECT 
    month,
    ROUND(revenue, 2) AS current_revenue,
    ROUND(LAG(revenue, 1) OVER (ORDER BY month), 2) AS prior_month_revenue,
    ROUND((revenue - LAG(revenue, 1) OVER (ORDER BY month)) * 100.0 / NULLIF(LAG(revenue, 1) OVER (ORDER BY month), 0), 2) AS mom_growth_pct
FROM monthly_rev;

-- Q4: Year-over-Year (YoY) Revenue Growth Rate
WITH yearly_rev AS (
    SELECT 
        strftime('%Y', order_date) AS yr,
        strftime('%m', order_date) AS mth,
        SUM(item_revenue) AS revenue
    FROM vw_order_details
    WHERE order_status != 'Cancelled'
    GROUP BY yr, mth
)
SELECT 
    mth AS month_of_year,
    ROUND(MAX(CASE WHEN yr = '2024' THEN revenue END), 2) AS rev_2024,
    ROUND(MAX(CASE WHEN yr = '2025' THEN revenue END), 2) AS rev_2025,
    ROUND((MAX(CASE WHEN yr = '2025' THEN revenue END) - MAX(CASE WHEN yr = '2024' THEN revenue END)) * 100.0 / NULLIF(MAX(CASE WHEN yr = '2024' THEN revenue END), 0), 2) AS yoy_growth_pct
FROM yearly_rev
GROUP BY mth
ORDER BY mth;

-- Q5: Top 10 High-Value Customers (RANK Window Function)
SELECT 
    customer_id,
    customer_name,
    customer_type,
    ROUND(lifetime_revenue, 2) AS total_spend,
    RANK() OVER (ORDER BY lifetime_revenue DESC) AS spending_rank
FROM vw_customer_summary
LIMIT 10;

-- Q6: Top 10 Revenue-Generating Products
SELECT 
    p.product_id,
    p.product_name,
    p.category,
    SUM(oi.quantity) AS units_sold,
    ROUND(SUM(oi.revenue), 2) AS total_revenue
FROM order_items oi
JOIN products p ON oi.product_id = p.product_id
JOIN orders o ON oi.order_id = o.order_id
WHERE o.order_status != 'Cancelled'
GROUP BY p.product_id
ORDER BY total_revenue DESC
LIMIT 10;

-- Q7: Bottom 10 Products by Profitability (Margin Bleeders)
SELECT 
    p.product_id,
    p.product_name,
    p.category,
    SUM(oi.quantity) AS units_sold,
    ROUND(SUM(oi.revenue), 2) AS total_revenue,
    ROUND(SUM(oi.profit), 2) AS total_profit
FROM order_items oi
JOIN products p ON oi.product_id = p.product_id
JOIN orders o ON oi.order_id = o.order_id
WHERE o.order_status != 'Cancelled'
GROUP BY p.product_id
ORDER BY total_profit ASC
LIMIT 10;

-- Q8: Category Profitability & Margin Matrix
SELECT 
    p.category,
    COUNT(DISTINCT p.product_id) AS total_skus,
    SUM(oi.quantity) AS total_units_sold,
    ROUND(SUM(oi.revenue), 2) AS gross_revenue,
    ROUND(SUM(oi.profit), 2) AS gross_profit,
    ROUND(SUM(oi.profit) * 100.0 / NULLIF(SUM(oi.revenue), 0), 2) AS category_margin_pct
FROM order_items oi
JOIN products p ON oi.product_id = p.product_id
JOIN orders o ON oi.order_id = o.order_id
WHERE o.order_status != 'Cancelled'
GROUP BY p.category
ORDER BY gross_profit DESC;

-- Q9: Regional Revenue & Order Breakdown
SELECT 
    c.region,
    COUNT(DISTINCT c.customer_id) AS customer_count,
    COUNT(DISTINCT o.order_id) AS total_orders,
    ROUND(SUM(oi.revenue), 2) AS total_revenue,
    ROUND(SUM(oi.revenue) / NULLIF(COUNT(DISTINCT o.order_id), 0), 2) AS regional_aov
FROM customers c
JOIN orders o ON c.customer_id = o.customer_id
JOIN order_items oi ON o.order_id = oi.order_id
WHERE o.order_status != 'Cancelled'
GROUP BY c.region
ORDER BY total_revenue DESC;

-- Q10: Customer Repeat Purchase Rate
WITH customer_orders AS (
    SELECT 
        customer_id,
        COUNT(order_id) AS order_count
    FROM orders
    WHERE order_status != 'Cancelled'
    GROUP BY customer_id
)
SELECT 
    COUNT(CASE WHEN order_count > 1 THEN 1 END) AS repeat_customers,
    COUNT(customer_id) AS total_buying_customers,
    ROUND(COUNT(CASE WHEN order_count > 1 THEN 1 END) * 100.0 / COUNT(customer_id), 2) AS repeat_purchase_rate_pct
FROM customer_orders;

-- Q11: Average Order Value (AOV) by Sales Channel
SELECT 
    sales_channel,
    COUNT(DISTINCT order_id) AS order_count,
    ROUND(SUM(item_revenue), 2) AS channel_revenue,
    ROUND(SUM(item_revenue) / COUNT(DISTINCT order_id), 2) AS channel_aov
FROM vw_order_details
WHERE order_status != 'Cancelled'
GROUP BY sales_channel
ORDER BY channel_revenue DESC;

-- Q12: Customer Spending Percentiles (NTILE Window Function)
SELECT 
    customer_id,
    customer_name,
    ROUND(lifetime_revenue, 2) AS total_revenue,
    NTILE(5) OVER (ORDER BY lifetime_revenue DESC) AS wealth_quintile
FROM vw_customer_summary
WHERE total_orders > 0;

-- Q13: Revenue Concentration (Top 10% Customers Revenue Share)
WITH RankedCust AS (
    SELECT 
        customer_id,
        lifetime_revenue,
        NTILE(10) OVER (ORDER BY lifetime_revenue DESC) AS decile
    FROM vw_customer_summary
    WHERE total_orders > 0
)
SELECT 
    decile,
    COUNT(customer_id) AS customer_count,
    ROUND(SUM(lifetime_revenue), 2) AS decile_revenue,
    ROUND(SUM(lifetime_revenue) * 100.0 / (SELECT SUM(lifetime_revenue) FROM vw_customer_summary), 2) AS pct_of_total_revenue
FROM RankedCust
GROUP BY decile
ORDER BY decile;

-- Q14: Customer Retention Rate by Sign-up Cohort
WITH CohortSizes AS (
    SELECT 
        strftime('%Y-%m', signup_date) AS cohort_month,
        COUNT(customer_id) AS cohort_size
    FROM customers
    GROUP BY cohort_month
),
CohortActivity AS (
    SELECT 
        strftime('%Y-%m', c.signup_date) AS cohort_month,
        COUNT(DISTINCT o.customer_id) AS active_customers
    FROM customers c
    JOIN orders o ON c.customer_id = o.customer_id
    WHERE o.order_date > c.signup_date AND o.order_status != 'Cancelled'
    GROUP BY cohort_month
)
SELECT 
    cs.cohort_month,
    cs.cohort_size,
    COALESCE(ca.active_customers, 0) AS retained_customers,
    ROUND(COALESCE(ca.active_customers, 0) * 100.0 / cs.cohort_size, 2) AS cohort_retention_pct
FROM CohortSizes cs
LEFT JOIN CohortActivity ca ON cs.cohort_month = ca.cohort_month
ORDER BY cs.cohort_month;

-- Q15: Cohort Retention Matrix (First Purchase Month vs Activity Month)
WITH FirstOrders AS (
    SELECT customer_id, MIN(order_date) AS first_order_date
    FROM orders WHERE order_status != 'Cancelled' GROUP BY customer_id
)
SELECT 
    strftime('%Y-%m', fo.first_order_date) AS cohort_start,
    strftime('%Y-%m', o.order_date) AS activity_month,
    COUNT(DISTINCT o.customer_id) AS active_users
FROM orders o
JOIN FirstOrders fo ON o.customer_id = fo.customer_id
WHERE o.order_status != 'Cancelled'
GROUP BY cohort_start, activity_month
ORDER BY cohort_start, activity_month;

-- Q16: 30-Day Rolling Revenue Average (OVER Window Function)
WITH DailyRev AS (
    SELECT order_date, SUM(revenue) AS daily_revenue
    FROM order_items oi JOIN orders o ON oi.order_id = o.order_id
    WHERE o.order_status != 'Cancelled'
    GROUP BY order_date
)
SELECT 
    order_date,
    ROUND(daily_revenue, 2) AS daily_revenue,
    ROUND(AVG(daily_revenue) OVER (ORDER BY order_date ROWS BETWEEN 29 PRECEDING AND CURRENT ROW), 2) AS rolling_30d_avg_revenue
FROM DailyRev;

-- Q17: Cumulative Running Total Revenue Over Time
WITH DailyRev AS (
    SELECT order_date, SUM(revenue) AS daily_revenue
    FROM order_items oi JOIN orders o ON oi.order_id = o.order_id
    WHERE o.order_status != 'Cancelled'
    GROUP BY order_date
)
SELECT 
    order_date,
    ROUND(daily_revenue, 2) AS daily_revenue,
    ROUND(SUM(daily_revenue) OVER (ORDER BY order_date), 2) AS cumulative_running_revenue
FROM DailyRev;

-- Q18: Product Return Rate by Category
SELECT 
    p.category,
    COUNT(oi.product_id) AS total_items_sold,
    COUNT(r.return_id) AS total_returned_items,
    ROUND(COUNT(r.return_id) * 100.0 / NULLIF(COUNT(oi.product_id), 0), 2) AS return_rate_pct
FROM order_items oi
JOIN products p ON oi.product_id = p.product_id
LEFT JOIN returns r ON oi.order_id = r.order_id AND oi.product_id = r.product_id
GROUP BY p.category
ORDER BY return_rate_pct DESC;

-- Q19: High Discount Impact on Profit Margins
SELECT 
    CASE 
        WHEN discount = 0.0 THEN '0% (Full Price)'
        WHEN discount <= 0.10 THEN '1% - 10% Discount'
        WHEN discount <= 0.20 THEN '11% - 20% Discount'
        ELSE '> 20% Heavy Discount'
    END AS discount_bracket,
    COUNT(*) AS item_count,
    ROUND(SUM(revenue), 2) AS total_revenue,
    ROUND(SUM(profit), 2) AS total_profit,
    ROUND(SUM(profit) * 100.0 / NULLIF(SUM(revenue), 0), 2) AS margin_pct
FROM order_items
GROUP BY discount_bracket
ORDER BY margin_pct DESC;

-- Q20: Marketing ROAS by Channel
SELECT 
    m.channel,
    ROUND(SUM(m.spend), 2) AS total_spend,
    SUM(m.conversions) AS total_conversions,
    ROUND(COALESCE(SUM(c.customer_revenue), 0), 2) AS total_channel_revenue,
    ROUND(COALESCE(SUM(c.customer_revenue), 0) / NULLIF(SUM(m.spend), 0), 2) AS roas
FROM marketing m
LEFT JOIN customers c ON m.channel = c.acquisition_channel
GROUP BY m.channel
ORDER BY roas DESC;

-- Q21: Historical Customer Lifetime Value (CLV)
SELECT 
    customer_id,
    customer_name,
    acquisition_channel,
    ROUND(customer_revenue, 2) AS total_revenue,
    ROUND(customer_profit, 2) AS total_profit,
    order_frequency,
    average_order_value
FROM customer_features
WHERE order_frequency > 0
ORDER BY total_revenue DESC
LIMIT 15;

-- Q22: At-Risk High-Value Customers (Recency > 90 Days)
SELECT 
    customer_id,
    customer_name,
    customer_type,
    days_since_last_order,
    order_frequency,
    ROUND(customer_revenue, 2) AS past_revenue
FROM customer_features
WHERE days_since_last_order > 90 AND customer_revenue >= 500
ORDER BY past_revenue DESC;

-- Q23: Quarterly Customer Churn Rate
WITH CustomerQuarterStatus AS (
    SELECT 
        c.customer_id,
        '2025-Q4' AS quarter,
        MAX(o.order_date) AS last_purchase
    FROM customers c
    LEFT JOIN orders o ON c.customer_id = o.customer_id AND o.order_date <= '2025-12-31'
    GROUP BY c.customer_id
)
SELECT 
    quarter,
    COUNT(customer_id) AS total_customers,
    COUNT(CASE WHEN last_purchase IS NULL OR JULIANDAY('2025-12-31') - JULIANDAY(last_purchase) > 90 THEN 1 END) AS churned_customers,
    ROUND(COUNT(CASE WHEN last_purchase IS NULL OR JULIANDAY('2025-12-31') - JULIANDAY(last_purchase) > 90 THEN 1 END) * 100.0 / COUNT(customer_id), 2) AS churn_rate_pct
FROM CustomerQuarterStatus;

-- Q24: VIP Customer Profile Analysis
SELECT 
    customer_type,
    COUNT(customer_id) AS total_customers,
    ROUND(AVG(customer_revenue), 2) AS avg_revenue,
    ROUND(AVG(customer_profit), 2) AS avg_profit,
    ROUND(AVG(order_frequency), 1) AS avg_order_count
FROM customer_features
GROUP BY customer_type;

-- Q25: Low-Margin High-Volume Products ("Profit Bleeders")
SELECT 
    p.product_id,
    p.product_name,
    p.category,
    SUM(oi.quantity) AS total_units,
    ROUND(SUM(oi.revenue), 2) AS total_revenue,
    ROUND(SUM(oi.profit), 2) AS total_profit,
    ROUND(SUM(oi.profit) * 100.0 / NULLIF(SUM(oi.revenue), 0), 2) AS profit_margin_pct
FROM order_items oi
JOIN products p ON oi.product_id = p.product_id
GROUP BY p.product_id
HAVING SUM(oi.quantity) > 500 AND profit_margin_pct < 15.0
ORDER BY total_units DESC;

-- Q26: High-Return Products ("Quality Alert")
SELECT 
    p.product_id,
    p.product_name,
    p.category,
    COUNT(oi.order_id) AS times_ordered,
    COUNT(r.return_id) AS times_returned,
    ROUND(COUNT(r.return_id) * 100.0 / NULLIF(COUNT(oi.order_id), 0), 2) AS return_rate_pct
FROM order_items oi
JOIN products p ON oi.product_id = p.product_id
LEFT JOIN returns r ON oi.order_id = r.order_id AND oi.product_id = r.product_id
GROUP BY p.product_id
HAVING times_ordered >= 50 AND return_rate_pct > 8.0
ORDER BY return_rate_pct DESC;

-- Q27: Sales Channel Profitability Comparison
SELECT 
    o.sales_channel,
    COUNT(DISTINCT o.order_id) AS total_orders,
    ROUND(SUM(oi.revenue), 2) AS total_revenue,
    ROUND(SUM(oi.profit), 2) AS total_profit,
    ROUND(SUM(oi.profit) * 100.0 / NULLIF(SUM(oi.revenue), 0), 2) AS channel_margin_pct
FROM orders o
JOIN order_items oi ON o.order_id = oi.order_id
WHERE o.order_status != 'Cancelled'
GROUP BY o.sales_channel
ORDER BY total_profit DESC;

-- Q28: Customer Acquisition Cost (CAC) vs Lifetime Value (LTV)
WITH ChannelMkt AS (
    SELECT channel, SUM(spend) AS total_spend, SUM(conversions) AS total_acquisitions
    FROM marketing GROUP BY channel
),
ChannelCust AS (
    SELECT acquisition_channel, SUM(customer_revenue) AS total_ltv
    FROM customer_features GROUP BY acquisition_channel
)
SELECT 
    m.channel,
    ROUND(m.total_spend / NULLIF(m.total_acquisitions, 0), 2) AS estimated_cac,
    ROUND(c.total_ltv / NULLIF(m.total_acquisitions, 0), 2) AS estimated_ltv,
    ROUND((c.total_ltv / NULLIF(m.total_acquisitions, 0)) / NULLIF(m.total_spend / NULLIF(m.total_acquisitions, 0), 0), 2) AS ltv_cac_ratio
FROM ChannelMkt m
JOIN ChannelCust c ON m.channel = c.acquisition_channel
ORDER BY ltv_cac_ratio DESC;

-- Q29: Average Revenue Per User (ARPU) by Acquisition Channel
SELECT 
    acquisition_channel,
    COUNT(customer_id) AS total_users,
    ROUND(SUM(customer_revenue), 2) AS channel_revenue,
    ROUND(SUM(customer_revenue) / COUNT(customer_id), 2) AS arpu
FROM customer_features
GROUP BY acquisition_channel
ORDER BY arpu DESC;

-- Q30: Order Frequency & Interval Distribution (LEAD Window Function)
WITH OrderGaps AS (
    SELECT 
        customer_id,
        order_date,
        LEAD(order_date, 1) OVER (PARTITION BY customer_id ORDER BY order_date) AS next_order_date
    FROM orders
    WHERE order_status != 'Cancelled'
)
SELECT 
    customer_id,
    order_date,
    next_order_date,
    CAST(JULIANDAY(next_order_date) - JULIANDAY(order_date) AS INT) AS days_to_next_order
FROM OrderGaps
WHERE next_order_date IS NOT NULL
LIMIT 20;
