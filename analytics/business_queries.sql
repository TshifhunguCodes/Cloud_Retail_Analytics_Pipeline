
-- Total sales by country
SELECT country, SUM(sales_amount) AS total_sales
FROM retail_sales
GROUP BY country
ORDER BY total_sales DESC;

-- Most purchased products
SELECT product, COUNT(*) AS purchases
FROM retail_sales
GROUP BY product
ORDER BY purchases DESC;

-- Average sale amount
SELECT AVG(sales_amount) AS average_sales
FROM retail_sales;

-- Total number of orders
SELECT COUNT(*) AS total_orders
FROM retail_sales;
