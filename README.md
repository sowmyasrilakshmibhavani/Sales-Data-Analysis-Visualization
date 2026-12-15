# 📊 Sales Data Analysis & Visualization

## 📌 Project Overview

Sales Data Analysis & Visualization is an end-to-end data analytics project focused on analyzing sales transactions, identifying business trends, evaluating product performance, and understanding customer purchasing behavior.

This project uses Python for data cleaning and exploratory data analysis, PostgreSQL for SQL-based analysis, and Streamlit with Plotly for interactive business intelligence dashboards.

## 🎯 Project Objectives

- Analyze overall sales and profitability.
- Identify monthly and regional sales trends.
- Evaluate product and category performance.
- Understand customer segments and purchasing patterns.
- Identify top-performing products and customers.
- Generate actionable business insights through data visualization.

## 🛠️ Technologies & Tools

| Category | Tools |
|---|---|
| Programming Language | Python |
| Data Analysis | Pandas, NumPy |
| Database | PostgreSQL |
| Data Visualization | Plotly |
| Dashboard Development | Streamlit |
| BI Tool | Power BI |
| Development Environment | VS Code |
| Version Control | Git, GitHub |

## 📂 Dataset Information

**Dataset:** Sample Superstore

The project uses the Sample Superstore dataset containing 9,994 records and 21 columns.

### Key Dataset Attributes

- Order ID
- Order Date
- Ship Date
- Customer ID
- Customer Name
- Segment
- Region
- State
- Category
- Sub-Category
- Product Name
- Sales
- Quantity
- Discount
- Profit

## ⚙️ Project Workflow

1. **Data Collection:** Obtained the Sample Superstore dataset.
2. **Data Cleaning:** Used Python and Pandas to remove duplicates, clean column names, and process date columns.
3. **Exploratory Data Analysis:** Analyzed sales, profit, customer segments, categories, and monthly performance.
4. **SQL Analysis:** Used PostgreSQL to calculate business KPIs and perform analytical queries.
5. **Data Visualization:** Developed interactive charts using Plotly.
6. **Dashboard Development:** Built an interactive Streamlit application with multiple analytical pages.
7. **Business Insights:** Identified sales patterns and product and customer performance.

## 📊 Dashboard Modules

### 1. Home Dashboard
- Total Sales
- Total Profit
- Total Orders
- Total Customers
- Quantity Sold
- Profit Margin
- Monthly Sales Trend
- Sales by Category
- Top 10 States by Sales
- Profit by Region
- Customer Segment Distribution
- Top 10 Products

### 2. Sales Analysis
- Monthly Revenue Trend
- Monthly Profit Trend
- Sales by Region
- Top 10 States by Revenue
- Sales by Shipping Mode

### 3. Product Analysis
- Sales by Category
- Profit by Category
- Sub-Category Performance
- Top 10 Products
- Product Performance Details

### 4. Customer Analysis
- Sales by Customer Segment
- Orders by Customer Segment
- Top 10 Customers
- Customer Sales vs Profit
- Customer Details

## 📈 Key Business Metrics

| KPI | Result |
|---|---:|
| Total Sales | $2,297,201.07 |
| Total Profit | $286,397.02 |
| Total Orders | 5,009 |
| Total Customers | 793 |
| Quantity Sold | 37,873 |
| Profit Margin | 12.47% |

## 🗂️ Project Structure

```text
Sales-Data-Analysis-Visualization/
│
├── app.py
├── requirements.txt
│
├── data/
│   ├── raw/
│   └──