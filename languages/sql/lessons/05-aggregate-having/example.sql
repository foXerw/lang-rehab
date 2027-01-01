SELECT shop, SUM(amount) FROM sales
WHERE amount > 0
GROUP BY shop HAVING COUNT(*) >= 2
ORDER BY shop;
