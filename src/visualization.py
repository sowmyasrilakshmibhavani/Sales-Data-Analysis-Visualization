
import pandas as pd
import plotly.express as px
from pathlib import Path

# Load cleaned dataset
df = pd.read_csv("data/processed/sales_cleaned.csv")

# Convert date
df["Order Date"] = pd.to_datetime(df["Order Date"])

# Create chart folder
output_folder = Path("reports/charts")
output_folder.mkdir(parents=True, exist_ok=True)

# 1. Sales by Category
category_sales = df.groupby("Category", as_index=False)["Sales"].sum()

fig1 = px.bar(
    category_sales,
    x="Category",
    y="Sales",
    title="Sales by Product Category",
    color="Category",
    text_auto=".2s"
)
fig1.write_html(output_folder / "sales_by_category.html")

# 2. Profit by Region
region_profit = df.groupby("Region", as_index=False)["Profit"].sum()

fig2 = px.bar(
    region_profit,
    x="Region",
    y="Profit",
    title="Profit by Region",
    color="Region",
    text_auto=".2s"
)
fig2.write_html(output_folder / "profit_by_region.html")

# 3. Sales by Segment
segment_sales = df.groupby("Segment", as_index=False)["Sales"].sum()

fig3 = px.pie(
    segment_sales,
    names="Segment",
    values="Sales",
    title="Sales Distribution by Customer Segment",
    hole=0.45
)
fig3.write_html(output_folder / "sales_by_segment.html")

# 4. Monthly Sales Trend
df["Order Month"] = df["Order Date"].dt.to_period("M").astype(str)

monthly_sales = (
    df.groupby("Order Month", as_index=False)["Sales"].sum()
)

fig4 = px.line(
    monthly_sales,
    x="Order Month",
    y="Sales",
    title="Monthly Sales Trend",
    markers=True
)
fig4.write_html(output_folder / "monthly_sales_trend.html")

print("All four interactive charts created successfully!")
print("Chart location:", output_folder.resolve())
