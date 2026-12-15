
-- ==========================================
-- PROJECT 4: SALES DATA ANALYSIS
-- ==========================================

-- 1. Total Sales, Profit and Quantity
SELECT
    ROUND(SUM(sales), 2) AS total_sales,
    ROUND(SUM(profit), 2) AS total_profit,
    SUM(quantity) AS total_quantity
FROM public.superstore_sales;


-- 2. Total Orders and Customers
SELECT
    COUNT(DISTINCT order_id) AS total_orders,
    COUNT(DISTINCT customer_id) AS total_customers
FROM public.superstore_sales;


-- 3. Profit Margin
SELECT
    ROUND(
        SUM(profit) / NULLIF(SUM(sales), 0) * 100, 2
    ) AS profit_margin_percentage
FROM public.superstore_sales;


-- 4. Sales by Category
SELECT
    category,
    ROUND(SUM(sales), 2) AS total_sales
FROM public.superstore_sales
GROUP BY category
ORDER BY total_sales DESC;


-- 5. Profit by Category
SELECT
    category,
    ROUND(SUM(profit), 2) AS total_profit
FROM public.superstore_sales
GROUP BY category
ORDER BY total_profit DESC;


-- 6. Regional Sales Performance
SELECT
    region,
    ROUND(SUM(sales), 2) AS total_sales,
    ROUND(SUM(profit), 2) AS total_profit
FROM public.superstore_sales
GROUP BY region
ORDER BY total_sales DESC;


-- 7. Sales by Customer Segment
SELECT
    segment,
    ROUND(SUM(sales), 2) AS total_sales
FROM public.superstore_sales
GROUP BY segment
ORDER BY total_sales DESC;


-- 8. Top 10 Products by Sales
SELECT
    product_name,
    ROUND(SUM(sales), 2) AS total_sales
FROM public.superstore_sales
GROUP BY product_name
ORDER BY total_sales DESC
LIMIT 10;


-- 9. Top 10 Customers by Sales
SELECT
    customer_name,
    ROUND(SUM(sales), 2) AS total_sales
FROM public.superstore_sales
GROUP BY customer_name
ORDER BY total_sales DESC
LIMIT 10;


-- 10. Monthly Sales Trend
SELECT
    DATE_TRUNC('month', order_date)::DATE AS sales_month,
    ROUND(SUM(sales), 2) AS monthly_sales
FROM public.superstore_sales
GROUP BY DATE_TRUNC('month', order_date)
ORDER BY sales_month;


-- 11. Yearly Sales Performance
SELECT
    EXTRACT(YEAR FROM order_date) AS sales_year,
    ROUND(SUM(sales), 2) AS total_sales,
    ROUND(SUM(profit), 2) AS total_profit
FROM public.superstore_sales
GROUP BY EXTRACT(YEAR FROM order_date)
ORDER BY sales_year;


-- 12. Loss-Making Products
SELECT
    product_name,
    ROUND(SUM(sales), 2) AS total_sales,
    ROUND(SUM(profit), 2) AS total_profit
FROM public.superstore_sales
GROUP BY product_name
HAVING SUM(profit) < 0
ORDER BY total_profit ASC
LIMIT 10;


-- 13. Sales by Ship Mode
SELECT
    ship_mode,
    COUNT(DISTINCT order_id) AS total_orders,
    ROUND(SUM(sales), 2) AS total_sales
FROM public.superstore_sales
GROUP BY ship_mode
ORDER BY total_sales DESC;


-- 14. State-wise Sales and Profit
SELECT
    state,
    ROUND(SUM(sales), 2) AS total_sales,
    ROUND(SUM(profit), 2) AS total_profit
FROM public.superstore_sales
GROUP BY state
ORDER BY total_sales DESC;


-- 15. Discount vs Profit
SELECT
    discount,
    ROUND(AVG(profit), 2) AS average_profit,
    ROUND(SUM(sales), 2) AS total_sales
FROM public.superstore_sales
GROUP BY discount
ORDER BY discount;
