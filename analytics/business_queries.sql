
SELECT country, SUM(sales_amount) AS total_sales
FROM retail_sales
GROUP BY country
ORDER BY total_sales DESC;

SELECT product, COUNT(*) AS purchases
FROM retail_sales
GROUP BY product
ORDER BY purchases DESC;

SELECT AVG(sales_amount) AS average_sales
FROM retail_sales;
