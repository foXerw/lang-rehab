WITH totals AS (
    SELECT shop, SUM(amount) AS total FROM sales GROUP BY shop
)
SELECT shop, total FROM totals
WHERE total > (SELECT AVG(total) FROM totals)
ORDER BY shop;
