-- case
CREATE TABLE users(id INTEGER, name TEXT);
INSERT INTO users VALUES (2,'A'),(1,'A'),(3,'B');
CREATE TABLE orders(id INTEGER, uid INTEGER, paid INTEGER);
INSERT INTO orders VALUES (1,2,1),(2,2,1),(3,1,0);
-- expected [[1, 0], [2, 2], [3, 0]]

-- case
CREATE TABLE users(id INTEGER, name TEXT);
INSERT INTO users VALUES (9,'C');
CREATE TABLE orders(id INTEGER, uid INTEGER, paid INTEGER);
-- expected [[9, 0]]
