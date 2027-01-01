-- case
CREATE TABLE sales(id INTEGER, shop TEXT, amount INTEGER);
INSERT INTO sales VALUES (1,'a',3),(2,'a',0),(3,'b',2),(4,'b',3),(5,'b',-1);
-- expected [["b", 5]]

-- case
CREATE TABLE sales(id INTEGER, shop TEXT, amount INTEGER);
INSERT INTO sales VALUES (1,'x',5);
-- expected []
