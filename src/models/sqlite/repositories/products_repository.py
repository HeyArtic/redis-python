from sqlite3 import Connection as SqliteConnection

class ProductsRepository:
    def __init__(self, connection: SqliteConnection) -> None:
        self.conn = connection

    def find_product_by_name(self, product_name: str) -> tuple:
        cursor = self.conn.cursor()
        cursor.execute(
            "SELECT * FROM products WHERE name = ?", (product_name,)
        )
        return cursor.fetchone()

    def insert_product(self, name: str, price: float, quantity: int) -> None:
        cursor = self.conn.cursor()
        cursor.execute(
        '''
            INSERT INTO products (name, price, quantity)
            VALUES (?, ?, ?)
        ''',
        (name, price, quantity)
        )