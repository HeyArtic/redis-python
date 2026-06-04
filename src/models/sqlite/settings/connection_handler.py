from sqlite3 import Connection as SqliteConnection

class ConnectionHandler:
    def __init__(self) -> None:
        self.conn = None
        self.connection_string = "database.db"

    def connect(self) -> None:
        self.conn = SqliteConnection(self.connection_string)

    def get_connection(self) -> SqliteConnection:
        if self.conn is None:
            self.connect()
        return self.conn

connection_handler = ConnectionHandler()