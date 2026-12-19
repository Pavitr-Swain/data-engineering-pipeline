-- The same analytics as src/analytics.py, for running directly in PostgreSQL/SQLite.
SELECT category, COUNT(*) AS orders, ROUND(SUM(revenue_inr),2) AS revenue_inr
FROM orders GROUP BY category ORDER BY revenue_inr DESC;
SELECT city, COUNT(*) AS orders, ROUND(SUM(revenue_inr),2) AS revenue_inr
FROM orders GROUP BY city ORDER BY revenue_inr DESC;
SELECT product_name, SUM(quantity) AS units, ROUND(SUM(revenue_inr),2) AS revenue_inr
FROM orders GROUP BY product_name ORDER BY revenue_inr DESC LIMIT 5;
SELECT customer_id, COUNT(*) AS orders FROM orders
GROUP BY customer_id HAVING COUNT(*) > 1 ORDER BY orders DESC;
