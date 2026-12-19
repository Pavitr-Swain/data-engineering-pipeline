"""SQL analytics over the loaded warehouse table."""
QUERIES={
 "revenue_by_category":"SELECT category, COUNT(*) orders, ROUND(SUM(revenue_inr),2) revenue_inr FROM orders GROUP BY category ORDER BY revenue_inr DESC",
 "revenue_by_city":"SELECT city, COUNT(*) orders, ROUND(SUM(revenue_inr),2) revenue_inr FROM orders GROUP BY city ORDER BY revenue_inr DESC",
 "revenue_by_channel":"SELECT channel, COUNT(*) orders, ROUND(SUM(revenue_inr),2) revenue_inr FROM orders GROUP BY channel ORDER BY revenue_inr DESC",
 "top_products":"SELECT product_name, SUM(quantity) units, ROUND(SUM(revenue_inr),2) revenue_inr FROM orders GROUP BY product_name ORDER BY revenue_inr DESC LIMIT 5",
 "daily_revenue":"SELECT order_date, COUNT(*) orders, ROUND(SUM(revenue_inr),2) revenue_inr FROM orders GROUP BY order_date ORDER BY order_date",
 "repeat_customers":"SELECT COUNT(*) repeat_customers FROM (SELECT customer_id FROM orders GROUP BY customer_id HAVING COUNT(*)>1)",
 "rejection_reasons":"SELECT reasons, COUNT(*) n FROM rejected_events GROUP BY reasons ORDER BY n DESC"}
def run_all(c):
    return {k:[dict(r) for r in c.execute(q)] for k,q in QUERIES.items()}
