USE expense_database;

CREATE TABLE IF NOT EXISTS categories (
	id int NOT NULL AUTO_INCREMENT PRIMARY KEY,
	category text );


CREATE TABLE IF NOT EXISTS expenses (
	id int NOT NULL AUTO_INCREMENT PRIMARY KEY,
	amount int,
	note text,
	categoryId int,
	transactionDate date,
	CONSTRAINT category_constraint FOREIGN KEY (categoryId) REFERENCES categories (id) );