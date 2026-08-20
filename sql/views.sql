-- NEXORA ANALYTICAL VIEWS FOR REPORTING & BI PIPELINES

DROP VIEW IF EXISTS vw_order_details;
DROP VIEW IF EXISTS vw_customer_summary;
DROP VIEW IF EXISTS vw_monthly_performance;

-- 1. Order Details View
CREATE VIEW vw_order_details AS
SELECT 
    o.order_id,
    o.customer_id,
    c.customer_name,
    c.region,
    c.acquisition_channel,
    c.customer_type,
    o.order_date,
    o.payment_method,
    o.sales_channel,
    o.order_status,
    oi.product_id,
    p.product_name,
    p.category,
    p.subcategory,
    oi.quantity,
    oi.unit_price,
    oi.discount,
    oi.cost AS item_cogs,
    oi.revenue AS item_revenue,
    oi.profit AS item_profit
FROM orders o
JOIN customers c ON o.customer_id = c.customer_id
JOIN order_items oi ON o.order_id = oi.order_id
JOIN products p ON oi.product_id = p.product_id;

-- 2. Customer Summary View
CREATE VIEW vw_customer_summary AS
SELECT 
    c.customer_id,
    c.customer_name,
    c.gender,
    c.age,
    c.city,
    c.state,
    c.region,
    c.signup_date,
    c.acquisition_channel,
    c.customer_type,
    COUNT(DISTINCT CASE WHEN o.order_status != 'Cancelled' THEN o.order_id END) AS total_orders,
    COALESCE(SUM(CASE WHEN o.order_status != 'Cancelled' THEN oi.revenue END), 0.0) AS lifetime_revenue,
    COALESCE(SUM(CASE WHEN o.order_status != 'Cancelled' THEN oi.profit END), 0.0) AS lifetime_profit,
    MAX(o.order_date) AS last_order_date
FROM customers c
LEFT JOIN orders o ON c.customer_id = o.customer_id
LEFT JOIN order_items oi ON o.order_id = oi.order_id
GROUP BY c.customer_id;

-- 3. Monthly Performance View
CREATE VIEW vw_monthly_performance AS
SELECT 
    strftime('%Y-%m', o.order_date) AS year_month,
    COUNT(DISTINCT o.order_id) AS total_orders,
    COUNT(DISTINCT o.customer_id) AS active_customers,
    SUM(oi.revenue) AS gross_revenue,
    SUM(oi.cost) AS total_cogs,
    SUM(oi.profit) AS gross_profit,
    ROUND(SUM(oi.profit) / NULLIF(SUM(oi.revenue), 0), 4) AS profit_margin,
    ROUND(SUM(oi.revenue) / COUNT(DISTINCT o.order_id), 2) AS average_order_value
FROM orders o
JOIN order_items oi ON o.order_id = oi.order_id
WHERE o.order_status != 'Cancelled'
GROUP BY strftime('%Y-%m', o.order_date);
