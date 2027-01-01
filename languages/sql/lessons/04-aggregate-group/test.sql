-- case
CREATE TABLE sales(id INTEGER, shop TEXT, amount INTEGER);
INSERT INTO sales VALUES (1,'b',NULL),(2,'a',4),(3,'a',NULL);
-- expected [["a", 2, 4], ["b", 1, 0]]

-- case
CREATE TABLE sales(id INTEGER, shop TEXT, amount INTEGER);
INSERT INTO sales VALUES (1,'c',6),(2,'c',-1);
-- expected [["c", 2, 5]]
