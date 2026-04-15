-- 1. Total Sales per Region
SELECT region, SUM(sales) AS total_sales
FROM sales
GROUP BY region
ORDER BY total_sales DESC;

-- 2. Top 5 Products
SELECT product, SUM(sales) AS total_sales
FROM sales
GROUP BY product
ORDER BY total_sales DESC
LIMIT 5;

-- 3. Monthly Sales Trend
SELECT DATE_TRUNC('month', order_date) AS month,
       SUM(sales) AS total_sales
FROM sales
GROUP BY month
ORDER BY month;

-- 4. Profit Margin Analysis
SELECT product,
       AVG(profit_margin) AS avg_profit_margin
FROM sales
GROUP BY product
ORDER BY avg_profit_margin DESC;