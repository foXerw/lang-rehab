-- case
CREATE TABLE users(id INTEGER, login TEXT, nickname TEXT);
INSERT INTO users VALUES (2,'xu',''),(1,'he',NULL),(3,'li','Lee');
-- expected [["he"], [""], ["Lee"]]

-- case
CREATE TABLE users(id INTEGER, login TEXT, nickname TEXT);
INSERT INTO users VALUES (1,'a',NULL);
-- expected [["a"]]
