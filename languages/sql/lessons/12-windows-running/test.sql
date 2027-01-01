-- case
CREATE TABLE sales(id INTEGER, shop TEXT, amount INTEGER);
INSERT INTO sales VALUES (3,'x',-2),(2,'y',6),(1,'x',9),(4,'y',1);
-- expected [[1, 9], [2, 6], [3, 7], [4, 7]]

-- case
CREATE TABLE sales(id INTEGER, shop TEXT, amount INTEGER);
INSERT INTO sales VALUES (7,'z',0);
-- expected [[7, 0]]
