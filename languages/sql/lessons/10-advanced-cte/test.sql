-- case
CREATE TABLE sales(id INTEGER, shop TEXT, amount INTEGER);
INSERT INTO sales VALUES (1,'x',3),(2,'x',3),(3,'y',5);
-- expected [["x", 6]]

-- case
CREATE TABLE sales(id INTEGER, shop TEXT, amount INTEGER);
INSERT INTO sales VALUES (1,'z',4),(2,'w',4);
-- expected []
