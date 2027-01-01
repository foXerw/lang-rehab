SELECT shop,
       SUM(CASE WHEN amount > 0 THEN 1 ELSE 0 END),
       SUM(CASE WHEN amount < 0 THEN 1 ELSE 0 END)
FROM sales GROUP BY shop ORDER BY shop;
