-- NEXORA E-COMMERCE ANALYTICS DATABASE SCHEMA
-- Relational Database Model for SQLite / PostgreSQL / MySQL Compatibility

-- Drop existing tables if re-initializing
DROP TABLE IF EXISTS returns;
DROP TABLE IF EXISTS order_items;
DROP TABLE IF EXISTS orders;
DROP TABLE IF EXISTS marketing;
DROP TABLE IF EXISTS products;
DROP TABLE IF EXISTS customers;

-- 1. CUSTOMERS TABLE
CREATE TABLE customers (
    customer_id TEXT PRIMARY KEY,
    customer_name TEXT NOT NULL,
    gender TEXT,
    age INTEGER,
    city TEXT NOT NULL,
    state TEXT NOT NULL,
    region TEXT NOT NULL,
    signup_date DATE NOT NULL,
    acquisition_channel TEXT NOT NULL,
    customer_type TEXT NOT NULL DEFAULT 'Standard'
);

-- 2. PRODUCTS TABLE
CREATE TABLE products (
    product_id TEXT PRIMARY KEY,
    product_name TEXT NOT NULL,
    category TEXT NOT NULL,
    subcategory TEXT NOT NULL,
    brand TEXT NOT NULL,
    supplier TEXT NOT NULL,
    cost_price REAL NOT NULL CHECK (cost_price >= 0),
    selling_price REAL NOT NULL CHECK (selling_price >= 0),
    launch_date DATE NOT NULL
);

-- 3. MARKETING CAMPAIGNS TABLE
CREATE TABLE marketing (
    campaign_id TEXT PRIMARY KEY,
    campaign_name TEXT NOT NULL,
    channel TEXT NOT NULL,
    campaign_start DATE NOT NULL,
    campaign_end DATE NOT NULL,
    spend REAL NOT NULL CHECK (spend >= 0),
    impressions INTEGER NOT NULL CHECK (impressions >= 0),
    clicks INTEGER NOT NULL CHECK (clicks >= 0),
    conversions INTEGER NOT NULL CHECK (conversions >= 0)
);

-- 4. ORDERS TABLE
CREATE TABLE orders (
    order_id TEXT PRIMARY KEY,
    customer_id TEXT NOT NULL,
    order_date DATE NOT NULL,
    payment_method TEXT NOT NULL,
    shipping_method TEXT NOT NULL,
    region TEXT NOT NULL,
    sales_channel TEXT NOT NULL,
    order_status TEXT NOT NULL,
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id) ON DELETE CASCADE
);

-- 5. ORDER_ITEMS TABLE
CREATE TABLE order_items (
    order_id TEXT NOT NULL,
    product_id TEXT NOT NULL,
    quantity INTEGER NOT NULL CHECK (quantity > 0),
    unit_price REAL NOT NULL CHECK (unit_price >= 0),
    discount REAL NOT NULL DEFAULT 0.0 CHECK (discount >= 0.0 AND discount <= 1.0),
    cost REAL NOT NULL CHECK (cost >= 0),
    revenue REAL NOT NULL,
    profit REAL NOT NULL,
    PRIMARY KEY (order_id, product_id),
    FOREIGN KEY (order_id) REFERENCES orders(order_id) ON DELETE CASCADE,
    FOREIGN KEY (product_id) REFERENCES products(product_id) ON DELETE RESTRICT
);

-- 6. RETURNS TABLE
CREATE TABLE returns (
    return_id TEXT PRIMARY KEY,
    order_id TEXT NOT NULL,
    product_id TEXT NOT NULL,
    return_date DATE NOT NULL,
    return_reason TEXT NOT NULL,
    refund_amount REAL NOT NULL CHECK (refund_amount >= 0),
    FOREIGN KEY (order_id) REFERENCES orders(order_id) ON DELETE CASCADE,
    FOREIGN KEY (product_id) REFERENCES products(product_id) ON DELETE RESTRICT
);

-- INDEXES FOR PERFORMANCE OPTIMIZATION
CREATE INDEX idx_customers_signup ON customers(signup_date);
CREATE INDEX idx_customers_channel ON customers(acquisition_channel);
CREATE INDEX idx_customers_region ON customers(region);

CREATE INDEX idx_products_category ON products(category);
CREATE INDEX idx_products_subcategory ON products(subcategory);

CREATE INDEX idx_orders_customer ON orders(customer_id);
CREATE INDEX idx_orders_date ON orders(order_date);
CREATE INDEX idx_orders_status ON orders(order_status);
CREATE INDEX idx_orders_region ON orders(region);

CREATE INDEX idx_order_items_product ON order_items(product_id);
CREATE INDEX idx_order_items_order ON order_items(order_id);

CREATE INDEX idx_returns_order ON returns(order_id);
CREATE INDEX idx_returns_date ON returns(return_date);

CREATE INDEX idx_marketing_channel ON marketing(channel);
