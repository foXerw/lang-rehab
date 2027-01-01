SELECT u.id FROM users AS u
WHERE NOT EXISTS (SELECT 1 FROM orders AS o WHERE o.uid = u.id)
ORDER BY u.id;
