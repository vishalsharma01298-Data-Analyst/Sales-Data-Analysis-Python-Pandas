import pandas as pd
import numpy as np

# 1. Sample Sales Dataset (Replace with pd.read_csv('sales_data.csv') for real files)
data = {
    'order_id': [101, 102, 103, 104, 105, 105, 106, 107, 108],
    'order_date': [
        '2026-01-05', '2026-01-12', '2026-02-03', '2026-02-18',
        '2026-03-07', '2026-03-07', '2026-03-21', '2026-04-10', '2026-04-22'
    ],
    'customer_id': ['C01', 'C02', 'C01', 'C03', 'C02', 'C02', 'C04', 'C01', 'C05'],
    'region': ['North', 'South', 'North', 'West', 'South', 'South', 'East', np.nan, 'North'],
    'product': ['Product A', 'Product B', 'Product A', 'Product C', 'Product B', 'Product B', 'Product A', 'Product C', 'Product B'],
    'quantity': [2, 1, 3, 2, 4, 4, 1, 2, 3],
    'unit_price': [500, 800, 500, 650, 800, 800, 500, 650, 800],
    'order_status': ['Delivered', 'Delivered', 'Delayed', 'Cancelled', 'Delivered', 'Delivered', 'Delivered', 'Delivered', 'Delivered']
}

df = pd.DataFrame(data)

# 2. Data Cleaning
df = df.drop_duplicates(subset=['order_id'])          # Remove duplicate orders
df['order_date'] = pd.to_datetime(df['order_date'])   # Convert to datetime
df['region'] = df['region'].fillna('Unknown')         # Fill missing region values

# Exclude cancelled orders for revenue analysis
df_clean = df[df['order_status'] != 'Cancelled'].copy()

# 3. Feature Engineering
df_clean['revenue'] = df_clean['quantity'] * df_clean['unit_price']
df_clean['order_month'] = df_clean['order_date'].dt.to_period('M')

# 4. Business KPIs
total_revenue = df_clean['revenue'].sum()
total_orders = df_clean['order_id'].nunique()
aov = total_revenue / total_orders

print("--- OVERALL BUSINESS KPIs ---")
print(f"Total Net Revenue : ₹{total_revenue:,.2f}")
print(f"Total Orders      : {total_orders}")
print(f"Avg Order Value   : ₹{aov:,.2f}\n")

# 5. Monthly Revenue Trend
monthly_rev = df_clean.groupby('order_month')['revenue'].sum().reset_index()
print("--- MONTHLY REVENUE ---")
print(monthly_rev, "\n")

# 6. Region-wise & Product-wise Performance
region_summary = df_clean.groupby('region').agg(
    orders=('order_id', 'nunique'),
    total_units=('quantity', 'sum'),
    revenue=('revenue', 'sum')
).sort_values(by='revenue', ascending=False)
print("--- REGION PERFORMANCE ---")
print(region_summary, "\n")

# 7. Repeat Customer Check
customer_orders = df_clean.groupby('customer_id')['order_id'].nunique()
repeat_customers = (customer_orders > 1).sum()
print(f"Repeat Customers  : {repeat_customers} out of {customer_orders.count()}")