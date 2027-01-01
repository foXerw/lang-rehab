SELECT shop, COUNT(*), COALESCE(SUM(amount), 0)
FROM sales GROUP BY shop
ORDER BY shop;
