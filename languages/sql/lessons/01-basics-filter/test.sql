-- case
CREATE TABLE products(id INTEGER, name TEXT, price INTEGER);
INSERT INTO products VALUES (3,'cup',24),(2,'tea',9),(1,'pot',20);
-- expected [["pot", 20], ["cup", 24]]

-- case
CREATE TABLE products(id INTEGER, name TEXT, price INTEGER);
INSERT INTO products VALUES (4,'box',1);
-- expected []
