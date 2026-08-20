import os
import random
import datetime
import numpy as np
import pandas as pd

# Set random seeds for reproducible synthetic dataset generation
np.random.seed(42)
random.seed(42)

def generate_nexora_dataset(output_dir="data/raw", sample_dir="data/sample"):
    os.makedirs(output_dir, exist_ok=True)
    os.makedirs(sample_dir, exist_ok=True)
    
    print("Generating Nexora Synthetic E-Commerce Dataset...")

    # 1. PRODUCTS
    categories = {
        "Electronics": {
            "Audio": [("Wireless Noise-Canceling Headphones", 120, 249.99), ("Bluetooth Portable Speaker", 35, 79.99), ("True Wireless Earbuds", 45, 99.99)],
            "Wearables": [("Smart Fitness Watch v2", 80, 179.99), ("Heart Rate Tracking Band", 30, 59.99)],
            "Computers": [("Ultra-Slim 15-inch Laptop", 650, 999.99), ("Ergonomic Mechanical Keyboard", 50, 119.99), ("4K Ultra HD Monitor", 220, 399.99), ("Precision Wireless Mouse", 20, 49.99)]
        },
        "Apparel": {
            "Men's": [("Performance Tech Fleece Hoodie", 22, 59.99), ("Classic Fit Stretch Denim", 25, 69.99), ("Breathable Athletic Polo", 15, 39.99)],
            "Women's": [("High-Waisted Seamless Leggings", 14, 49.99), ("Water-Resistant Winter Parka", 70, 189.99), ("Silk Blend Wrap Dress", 40, 109.99)],
            "Accessories": [("Genuine Leather Bifold Wallet", 12, 34.99), ("Polarized UV Sunglasses", 18, 45.00)]
        },
        "Home & Kitchen": {
            "Cookware": [("10-Piece Nonstick Cookware Set", 90, 199.99), ("Stainless Steel Espresso Maker", 45, 119.99), ("Chef Grade Japanese Knife Set", 60, 149.99)],
            "Decor": [("Handmade Ceramic Vase", 15, 39.99), ("Dimmable Smart Bedside Lamp", 22, 54.99)],
            "Appliances": [("Digital Air Fryer Oven 6Qt", 55, 129.99), ("Robotic Vacuum Cleaner", 160, 329.99)]
        },
        "Beauty & Care": {
            "Skincare": [("Hyaluronic Acid Serum 50ml", 8, 29.99), ("Anti-Aging Night Cream", 14, 49.99), ("Organic Botanical Cleanser", 7, 24.99)],
            "Haircare": [("Ionic Hair Dryer Pro", 35, 89.99), ("Argan Oil Hair Mask", 6, 22.99)]
        },
        "Sports & Outdoors": {
            "Fitness": [("Adjustable Dumbbell Set 50lbs", 110, 249.99), ("Non-Slip Yoga Mat 6mm", 10, 29.99), ("Resistance Bands Kit", 8, 19.99)],
            "Camping": [("Waterproof 4-Person Camping Tent", 75, 169.99), ("Thermal Insulation Sleeping Bag", 30, 69.99)]
        }
    }

    suppliers = ["Apex Logistics", "GlobalTech Supply", "Nordic Craft", "Veritas Imports", "Horizon Distribution"]
    brands = ["Nexora Core", "AuraTech", "Vanguard", "Lumina", "PeakForm", "UrbanStyle"]

    products_list = []
    prod_id_counter = 1
    for cat, subcats in categories.items():
        for subcat, items in subcats.items():
            for name, cost, price in items:
                products_list.append({
                    "product_id": f"PROD-{prod_id_counter:03d}",
                    "product_name": name,
                    "category": cat,
                    "subcategory": subcat,
                    "brand": random.choice(brands),
                    "supplier": random.choice(suppliers),
                    "cost_price": round(cost, 2),
                    "selling_price": round(price, 2),
                    "launch_date": (datetime.date(2023, 1, 1) + datetime.timedelta(days=random.randint(0, 300))).strftime("%Y-%m-%d")
                })
                prod_id_counter += 1

    df_products = pd.DataFrame(products_list)

    # 2. CUSTOMERS
    num_customers = 5500
    channels = ["Organic Search", "Google Ads", "Social Media", "Email", "Referral", "Affiliate"]
    channel_weights = [0.28, 0.25, 0.22, 0.12, 0.08, 0.05]
    
    cities_states = [
        ("New York", "NY", "East"), ("Los Angeles", "CA", "West"), ("Chicago", "IL", "Central"),
        ("Houston", "TX", "South"), ("Phoenix", "AZ", "West"), ("Philadelphia", "PA", "East"),
        ("San Antonio", "TX", "South"), ("San Diego", "CA", "West"), ("Dallas", "TX", "South"),
        ("San Jose", "CA", "West"), ("Austin", "TX", "South"), ("Jacksonville", "FL", "South"),
        ("Seattle", "WA", "West"), ("Denver", "CO", "West"), ("Boston", "MA", "East"),
        ("Miami", "FL", "South"), ("Atlanta", "GA", "South"), ("Minneapolis", "MN", "Central")
    ]

    first_names = ["James", "Mary", "John", "Patricia", "Robert", "Jennifer", "Michael", "Linda", "William", "Elizabeth",
                   "David", "Barbara", "Richard", "Susan", "Joseph", "Jessica", "Thomas", "Sarah", "Charles", "Karen",
                   "Christopher", "Nancy", "Daniel", "Lisa", "Matthew", "Betty", "Anthony", "Margaret", "Mark", "Sandra"]
    last_names = ["Smith", "Johnson", "Williams", "Brown", "Jones", "Garcia", "Miller", "Davis", "Rodriguez", "Martinez",
                  "Hernandez", "Lopez", "Gonzalez", "Wilson", "Anderson", "Thomas", "Taylor", "Moore", "Jackson", "Martin"]

    start_date = datetime.date(2024, 1, 1)
    end_date = datetime.date(2025, 12, 31)
    total_days = (end_date - start_date).days

    customers_list = []
    for i in range(1, num_customers + 1):
        signup_offset = random.randint(0, int(total_days * 0.85))
        c_signup = start_date + datetime.timedelta(days=signup_offset)
        c_type_rnd = random.random()
        c_type = "VIP" if c_type_rnd < 0.08 else ("Premium" if c_type_rnd < 0.30 else "Standard")
        city, state, region = random.choice(cities_states)
        
        customers_list.append({
            "customer_id": f"CUST-{i:05d}",
            "customer_name": f"{random.choice(first_names)} {random.choice(last_names)}",
            "gender": random.choice(["Male", "Female", "Non-Binary"]),
            "age": random.randint(18, 70),
            "city": city,
            "state": state,
            "region": region,
            "signup_date": c_signup.strftime("%Y-%m-%d"),
            "acquisition_channel": np.random.choice(channels, p=channel_weights),
            "customer_type": c_type
        })
    df_customers = pd.DataFrame(customers_list)

    # 3. MARKETING CAMPAIGNS
    campaigns = []
    camp_id = 1
    for year in [2024, 2025]:
        for ch in channels:
            for quarter in [1, 2, 3, 4]:
                spend = round(random.uniform(4000, 25000), 2)
                # Channel specific efficiency differences (ROAS logic)
                if ch in ["Email", "Organic Search"]:
                    mult = random.uniform(4.5, 7.5)
                elif ch in ["Google Ads", "Referral"]:
                    mult = random.uniform(3.0, 5.2)
                else:
                    mult = random.uniform(1.8, 3.8)
                    
                impressions = int(spend * random.uniform(40, 100))
                clicks = int(impressions * random.uniform(0.02, 0.06))
                conversions = int(clicks * random.uniform(0.04, 0.12))
                
                q_start_month = (quarter - 1) * 3 + 1
                q_start_date = datetime.date(year, q_start_month, 1)
                q_end_date = datetime.date(year, q_start_month + 2, 28)
                
                campaigns.append({
                    "campaign_id": f"CAMP-{camp_id:03d}",
                    "campaign_name": f"{ch} Q{quarter} {year} Growth",
                    "channel": ch,
                    "campaign_start": q_start_date.strftime("%Y-%m-%d"),
                    "campaign_end": q_end_date.strftime("%Y-%m-%d"),
                    "spend": spend,
                    "impressions": impressions,
                    "clicks": clicks,
                    "conversions": conversions
                })
                camp_id += 1
    df_marketing = pd.DataFrame(campaigns)

    # 4. ORDERS & ORDER ITEMS (Targeting >= 75,000 order items)
    num_orders = 30000
    payment_methods = ["Credit Card", "PayPal", "Apple Pay", "Debit Card"]
    shipping_methods = ["Standard", "Express", "Overnight"]
    
    # Weight customer selection to simulate repeat buyers (Pareto)
    # VIPs buy more often, some customers stop buying (churn)
    cust_ids = df_customers["customer_id"].values
    cust_weights = np.random.exponential(scale=1.0, size=num_customers)
    # Boost VIP weights
    vip_mask = df_customers["customer_type"] == "VIP"
    cust_weights[vip_mask] *= 3.5
    cust_weights /= cust_weights.sum()

    orders_list = []
    order_items_list = []
    returns_list = []

    order_id_counter = 1
    item_id_counter = 1
    return_id_counter = 1

    prod_records = df_products.to_dict("records")
    cust_dict = df_customers.set_index("customer_id").to_dict("index")

    # Generate dates with Q4 seasonality boost
    date_pool = []
    curr = start_date
    while curr <= end_date:
        # Boost Q4 (Nov, Dec)
        weight = 2.4 if curr.month in [11, 12] else (1.4 if curr.month in [5, 6] else 1.0)
        date_pool.append((curr, weight))
        curr += datetime.timedelta(days=1)

    dates, weights = zip(*date_pool)
    weights = np.array(weights) / sum(weights)

    print("Generating transactions and order items...")
    for _ in range(num_orders):
        order_id = f"ORD-{order_id_counter:06d}"
        
        # Pick customer
        cid = np.random.choice(cust_ids, p=cust_weights)
        c_info = cust_dict[cid]
        c_signup_date = datetime.datetime.strptime(c_info["signup_date"], "%Y-%m-%d").date()
        
        # Pick order date (must be >= signup_date)
        valid_indices = [idx for idx, d in enumerate(dates) if d >= c_signup_date]
        if not valid_indices:
            o_date = c_signup_date
        else:
            sub_w = weights[valid_indices] / weights[valid_indices].sum()
            chosen_idx = np.random.choice(valid_indices, p=sub_w)
            o_date = dates[chosen_idx]
            
        # Determine status
        status_rnd = random.random()
        if status_rnd < 0.05:
            status = "Cancelled"
        elif status_rnd < 0.12:
            status = "Returned"
        else:
            status = "Completed"

        payment = random.choice(payment_methods)
        shipping = random.choice(shipping_methods)

        orders_list.append({
            "order_id": order_id,
            "customer_id": cid,
            "order_date": o_date.strftime("%Y-%m-%d"),
            "payment_method": payment,
            "shipping_method": shipping,
            "region": c_info["region"],
            "sales_channel": random.choice(["Direct Web", "Mobile App", "Marketplace"]),
            "order_status": status
        })

        # Generate 1 to 5 items per order (average ~2.7 items = ~81,000 total items)
        num_items = random.choices([1, 2, 3, 4, 5], weights=[0.25, 0.35, 0.20, 0.12, 0.08])[0]
        
        selected_prods = random.sample(prod_records, num_items)
        
        for p in selected_prods:
            qty = random.choices([1, 2, 3, 4], weights=[0.75, 0.18, 0.05, 0.02])[0]
            unit_price = p["selling_price"]
            cogs_unit = p["cost_price"]
            
            # Discounts: 60% of items full price, others get 5% to 35% discount
            disc_rate = 0.0 if random.random() < 0.60 else round(random.choice([0.05, 0.10, 0.15, 0.20, 0.30, 0.35]), 2)
            
            item_rev = round(qty * unit_price * (1.0 - disc_rate), 2)
            item_cogs = round(qty * cogs_unit, 2)
            item_profit = round(item_rev - item_cogs, 2)
            
            order_items_list.append({
                "order_id": order_id,
                "product_id": p["product_id"],
                "quantity": qty,
                "unit_price": unit_price,
                "discount": disc_rate,
                "cost": item_cogs,
                "revenue": item_rev,
                "profit": item_profit
            })

            # Returns processing if order status is Returned
            if status == "Returned" or (status == "Completed" and random.random() < 0.03):
                ret_date = o_date + datetime.timedelta(days=random.randint(3, 20))
                if ret_date <= end_date:
                    returns_list.append({
                        "return_id": f"RET-{return_id_counter:06d}",
                        "order_id": order_id,
                        "product_id": p["product_id"],
                        "return_date": ret_date.strftime("%Y-%m-%d"),
                        "return_reason": random.choice(["Defective", "Wrong Size", "Not as Pictured", "Changed Mind", "Late Delivery"]),
                        "refund_amount": item_rev
                    })
                    return_id_counter += 1
                    
        order_id_counter += 1

    df_orders = pd.DataFrame(orders_list)
    df_order_items = pd.DataFrame(order_items_list)
    df_returns = pd.DataFrame(returns_list)

    print(f"Generated Dataset Stats:")
    print(f"  - Customers: {len(df_customers):,}")
    print(f"  - Products: {len(df_products):,}")
    print(f"  - Marketing Campaigns: {len(df_marketing):,}")
    print(f"  - Orders: {len(df_orders):,}")
    print(f"  - Order Items: {len(df_order_items):,}")
    print(f"  - Returns: {len(df_returns):,}")

    # Inject dirty data intentional flaws for Phase 4 Data Cleaning pipeline
    print("Injecting intentional dirty data anomalies for Data Cleaning Pipeline (Phase 4)...")
    # Missing customer ages (30 rows)
    df_customers.loc[df_customers.sample(30, random_state=1).index, "age"] = np.nan
    # Invalid negative prices/quantities (15 items)
    dirty_items_idx = df_order_items.sample(15, random_state=2).index
    df_order_items.loc[dirty_items_idx[:5], "quantity"] = -1
    df_order_items.loc[dirty_items_idx[5:10], "unit_price"] = -49.99
    # Duplicate customer records (10 rows)
    dupes = df_customers.sample(10, random_state=3).copy()
    df_customers = pd.concat([df_customers, dupes], ignore_index=True)
    # Inconsistent category casing (20 product rows)
    dirty_prod_idx = df_products.sample(15, random_state=4).index
    df_products.loc[dirty_prod_idx[:7], "category"] = "electronics"
    df_products.loc[dirty_prod_idx[7:], "category"] = "APPAREL"

    # Save RAW CSVs
    df_customers.to_csv(os.path.join(output_dir, "customers.csv"), index=False)
    df_products.to_csv(os.path.join(output_dir, "products.csv"), index=False)
    df_orders.to_csv(os.path.join(output_dir, "orders.csv"), index=False)
    df_order_items.to_csv(os.path.join(output_dir, "order_items.csv"), index=False)
    df_returns.to_csv(os.path.join(output_dir, "returns.csv"), index=False)
    df_marketing.to_csv(os.path.join(output_dir, "marketing.csv"), index=False)

    # Save Sample CSVs (1000 items)
    df_customers.head(200).to_csv(os.path.join(sample_dir, "customers_sample.csv"), index=False)
    df_products.head(50).to_csv(os.path.join(sample_dir, "products_sample.csv"), index=False)
    df_orders.head(400).to_csv(os.path.join(sample_dir, "orders_sample.csv"), index=False)
    df_order_items.head(1000).to_csv(os.path.join(sample_dir, "order_items_sample.csv"), index=False)
    df_returns.head(100).to_csv(os.path.join(sample_dir, "returns_sample.csv"), index=False)
    df_marketing.head(20).to_csv(os.path.join(sample_dir, "marketing_sample.csv"), index=False)

    print("Dataset generation completed successfully!")
    return len(df_order_items)

if __name__ == "__main__":
    generate_nexora_dataset()
