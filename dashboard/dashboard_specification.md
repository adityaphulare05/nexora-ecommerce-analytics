# Nexora Enterprise BI Dashboard — DAX & Data Model Specification

This specification documents the relational data model, star-schema layout, and exact DAX measures created for Power BI desktop deployment.

---

## 1. Data Model Architecture (Star Schema)

- **Fact Table 1**: `Fact_OrderItems` (`order_id`, `product_id`, `quantity`, `unit_price`, `discount`, `cost`, `revenue`, `profit`)
- **Fact Table 2**: `Fact_MarketingSpend` (`campaign_id`, `channel`, `spend`, `impressions`, `clicks`, `conversions`)
- **Dimension 1**: `Dim_Customers` (`customer_id`, `customer_name`, `gender`, `age`, `city`, `state`, `region`, `signup_date`, `acquisition_channel`, `customer_type`)
- **Dimension 2**: `Dim_Products` (`product_id`, `product_name`, `category`, `subcategory`, `brand`, `supplier`, `cost_price`, `selling_price`)
- **Dimension 3**: `Dim_Orders` (`order_id`, `customer_id`, `order_date`, `payment_method`, `shipping_method`, `sales_channel`, `order_status`)
- **Dimension 4**: `Dim_Date` (`Date`, `Year`, `Quarter`, `Month`, `MonthName`, `DayOfWeek`)

---

## 2. Production DAX Measures

### Financial KPIs
```dax
Total Revenue = SUM(Fact_OrderItems[revenue])

Total COGS = SUM(Fact_OrderItems[cost])

Total Gross Profit = [Total Revenue] - [Total COGS]

Profit Margin % = DIVIDE([Total Gross Profit], [Total Revenue], 0)

Total Orders = DISTINCTCOUNT(Dim_Orders[order_id])

Average Order Value (AOV) = DIVIDE([Total Revenue], [Total Orders], 0)

Total Units Sold = SUM(Fact_OrderItems[quantity])
```

### Customer & Churn DAX
```dax
Total Customers = DISTINCTCOUNT(Dim_Customers[customer_id])

Active Customers = CALCULATE([Total Customers], Dim_Customers[days_since_last_order] <= 90)

Churned Customers = CALCULATE([Total Customers], Dim_Customers[days_since_last_order] > 90)

Churn Rate % = DIVIDE([Churned Customers], [Total Customers], 0)

Repeat Purchase Rate % = 
DIVIDE(
    CALCULATE([Total Customers], Dim_Customers[order_frequency] > 1),
    [Total Customers],
    0
)

Historical Customer LTV = CALCULATE([Total Revenue], ALLEXCEPT(Dim_Customers, Dim_Customers[customer_id]))
```

### Marketing DAX
```dax
Total Marketing Spend = SUM(Fact_MarketingSpend[spend])

Blended ROAS = DIVIDE([Total Revenue], [Total Marketing Spend], 0)

Customer Acquisition Cost (CAC) = DIVIDE([Total Marketing Spend], SUM(Fact_MarketingSpend[conversions]), 0)

Click-Through Rate (CTR %) = DIVIDE(SUM(Fact_MarketingSpend[clicks]), SUM(Fact_MarketingSpend[impressions]), 0)
```
