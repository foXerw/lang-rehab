SELECT u.id, COUNT(o.id) FROM users AS u
LEFT JOIN orders AS o ON o.uid = u.id AND o.paid = 1
GROUP BY u.id ORDER BY u.id;
