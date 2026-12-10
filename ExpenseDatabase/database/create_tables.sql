USE expense_database;

CREATE TABLE IF NOT EXISTS categories (
	id int NOT NULL AUTO_INCREMENT PRIMARY KEY,
	description text );


CREATE TABLE IF NOT EXISTS expense (
	id int NOT NULL AUTO_INCREMENT PRIMARY KEY,
	amount int,
	description text,
	category int,
	CONSTRAINT category_constraint FOREIGN KEY (category) REFERENCES categories (id) );