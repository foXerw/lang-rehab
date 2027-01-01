-- case
CREATE TABLE users(id INTEGER, name TEXT);
INSERT INTO users VALUES (1,'A'),(2,'B');
CREATE TABLE orders(id INTEGER, uid INTEGER, paid INTEGER);
INSERT INTO orders VALUES (1,1,0),(2,NULL,1);
-- expected [[2]]

-- case
CREATE TABLE users(id INTEGER, name TEXT);
INSERT INTO users VALUES (4,'C');
CREATE TABLE orders(id INTEGER, uid INTEGER, paid INTEGER);
-- expected [[4]]
