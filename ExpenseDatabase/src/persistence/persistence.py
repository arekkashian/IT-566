from mysql import connector
from mysql.connector.pooling import (MySQLConnectionPool)

class MySQLPersistenceWrapper():
    def __init__(self, config:dict)->None
    self.config_dict = config
    self.DATABASE = config["database"]
    
    self.DB_CONFIG = {}
    self.DB_CONFIG['database'] = self.DATABASE["database"]
    self.DB_CONFIG['host'] = self.DATABASE["host"]
    self.DB_CONFIG['user'] = self.DATABASE["user"]
    self.DB_CONFIG['password'] = self.DATABASE["password"]
    self.DB_CONFIG['port'] = self.DATABASE["port"]
    
    self._connection_pool = self._initialize_database_connection_pool(self.DB_CONFIG)
    
    self.SELECT_ALL_TRANSACTIONS = \
        f"SELECT transactionDate, amount, category, note " \
        f"FROM categories, expenses " \
        f"WHERE ('categories'.id = 'expenses'.categoryId)"
    
    self.SELECT_BY_CATEGORY = \
        f"SELECT transactionDate, amount, category, note " \
        f"FROM categories, expenses " \
        f"WHERE ('categories'.id = 'expenses'.categoryId) AND (category = %s)"
    
    self.SELECT_BY_DATE = \
        f"SELECT transactionDate, amount, category, note " \
        f"FROM categories, expenses " \
        f"WHERE ('categories'.id = 'expenses'.categoryId) AND (transactionDate between %s and %s)"

    self.SELECT_BY_BOTH = \
        f"SELECT transactionDate, amount, category, note " \
        f"FROM categories, expenses " \
        f"WHERE ('categories'.id = 'expenses'.categoryId) AND (transactionDate between %s and %s) AND (category = %s)"
    
    self.INSERT_TRANSACTION = \
        f"IF NOT EXISTS (SELECT * FROM categories WHERE categories.category = %s " \
        f"BEGIN INSERT INTO categories (category) VALUES ('%s') END"
        f"INSERT INTO expenses (amount, note, transactiondate, categoryId) VALUES ('%s', '%s', %s', SELECT id FROM categories WHERE ('%s' = category))"


    def select_all_transactions(self)->list:
        cursor = None
        results = None

        connection = self._connection_pool.get_connection()
        with connection:
            cursor = connection.cursor()
            with cursor:
                cursor.execute(self.SELECT_ALL_TRANSACTIONS)
                results = cursor.fetchall()
        return results
    
    
    def select_by_category(self, requestCategory:str)->list:
        cursor = None
        results = None

        connection = self._connection_pool.get_connection()
        with connection:
            cursor = connection.cursor()
            with cursor:
                cursor.execute(self.SELECT_BY_CATEGORY, ([requestCategory]))
                results = cursor.fetchall()
        return results
        
        
    def select_by_date(self, startDate:datetime, endDate:datetime)->list:
        cursor = None
        results = None

        connection = self._connection_pool.get_connection()
        with connection:
            cursor = connection.cursor()
            with cursor:
                cursor.execute(self.SELECT_BY_DATE, ([startDate, endDate]))
                results = cursor.fetchall()
        return results


    def select_by_both(self, startDate:datetime, endDate:datetime, requestCategory:str)->list:
        cursor = None
        results = None

        connection = self._connection_pool.get_connection()
        with connection:
            cursor = connection.cursor()
            with cursor:
                cursor.execute(self.SELECT_BY_BOTH, ([startDate, endDate, requestCategory]))
                results = cursor.fetchall()
        return results


    def insert_transaction(self, transactionTime:datetime, insertCategory:str, insertAmount:int, note:str):
        cursor = None
        
        connection = self._connection_pool.get_connection()
        with connection:
            cursor = connection.cursor()
            with cursor:
                cursor.execute(self.SELECT_BY_DATE, ([insertAmount, note, transactionTime, insertCategory]))



    def _initialize_database_connection_pool(self, config:dict)->MySQLConnectionPool:
        cnx_pool = MySQLConnectionPool()
        return cnx_pool