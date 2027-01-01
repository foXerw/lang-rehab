-- case
CREATE TABLE users(id INTEGER, name TEXT);
INSERT INTO users VALUES (2,'Li'),(1,'Ye');
CREATE TABLE orders(id INTEGER, uid INTEGER, paid INTEGER);
INSERT INTO orders VALUES (9,2,1),(7,1,0),(8,2,1),(5,3,1);
-- expected [[8, "Li"], [9, "Li"]]

-- case
CREATE TABLE users(id INTEGER, name TEXT);
INSERT INTO users VALUES (1,'A');
CREATE TABLE orders(id INTEGER, uid INTEGER, paid INTEGER);
-- expected []
