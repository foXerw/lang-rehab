-- case
CREATE TABLE sales(id INTEGER, shop TEXT, amount INTEGER);
INSERT INTO sales VALUES (1,'a',2),(2,'b',0),(3,'a',-7),(4,'a',5);
-- expected [["a", 2, 1], ["b", 0, 0]]

-- case
CREATE TABLE sales(id INTEGER, shop TEXT, amount INTEGER);
INSERT INTO sales VALUES (1,'x',NULL);
-- expected [["x", 0, 0]]
