
import pandas as pd
from pathlib import Path

# Load cleaned dataset
df = pd.read_csv("data/processed/sales_cleaned.csv")

# Convert dates
df["Order Date"] = pd.to_datetime(df["Order Date"])
df["Ship Date"] = pd.to_datetime(df["Ship Date"])

print("\n========== SALES BUSINESS ANALYSIS ==========")

# 1. Overall KPIs
total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
total_orders = df["Order ID"].nunique()
total_customers = df["Customer ID"].nunique()
total_products = df["Product ID"].nunique()
total_quantity = df["Quantity"].sum()

print("\n--- BUSINESS KPIs ---")
print("Total Sales:", round(total_sales, 2))
print("Total Profit:", round(total_profit, 2))
print("Total Orders:", total_orders)
print("Total Customers:", total_customers)
print("Unique Products:", total_products)
print("Total Quantity Sold:", total_quantity)

# 2. Profit margin
profit_margin = (total_profit / total_sales) * 100
print("\nProfit Margin:", round(profit_margin, 2), "%")

# 3. Sales by Category
print("\n--- SALES BY CATEGORY ---")
print(
    df.groupby("Category")["Sales"]
    .sum()
    .sort_values(ascending=False)
)

# 4. Profit by Region
print("\n--- PROFIT BY REGION ---")
print(
    df.groupby("Region")["Profit"]
    .sum()
    .sort_values(ascending=False)
)

# 5. Sales by Customer Segment
print("\n--- SALES BY SEGMENT ---")
print(
    df.groupby("Segment")["Sales"]
    .sum()
    .sort_values(ascending=False)
)

# 6. Top 10 Products
print("\n--- TOP 10 PRODUCTS BY SALES ---")
print(
    df.groupby("Product Name")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

# 7. Monthly Sales Trend
df["Order Month"] = df["Order Date"].dt.to_period("M").astype(str)

monthly_sales = (
    df.groupby("Order Month")["Sales"]
    .sum()
    .reset_index()
)

print("\n--- MONTHLY SALES ---")
print(monthly_sales)

# 8. Save analysis outputs
output_folder = Path("reports/analysis")
output_folder.mkdir(parents=True, exist_ok=True)

monthly_sales.to_csv(
    output_folder / "monthly_sales.csv", index=False
)

print("\nAnalysis completed successfully!")
print("Monthly sales report saved in reports/analysis/")
