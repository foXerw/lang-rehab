SELECT o.id, u.name FROM orders AS o
JOIN users AS u ON u.id = o.uid
WHERE o.paid = 1 ORDER BY o.id;
