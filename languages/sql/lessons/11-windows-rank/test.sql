-- case
CREATE TABLE sales(id INTEGER, shop TEXT, amount INTEGER);
INSERT INTO sales VALUES (3,'a',7),(1,'a',9),(2,'a',9),(4,'b',2);
-- expected [[1, 1], [2, 1], [3, 2], [4, 1]]

-- case
CREATE TABLE sales(id INTEGER, shop TEXT, amount INTEGER);
INSERT INTO sales VALUES (5,'a',1);
-- expected [[5, 1]]
