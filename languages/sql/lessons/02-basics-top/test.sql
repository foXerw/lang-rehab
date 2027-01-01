-- case
CREATE TABLE products(id INTEGER, name TEXT, price INTEGER);
INSERT INTO products VALUES (3,'a',7),(2,'b',9),(1,'c',7);
-- expected [[2], [1]]

-- case
CREATE TABLE products(id INTEGER, name TEXT, price INTEGER);
INSERT INTO products VALUES (4,'d',0);
-- expected [[4]]
