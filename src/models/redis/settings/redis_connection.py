from redis import Redis

class RedisConnection:
    def __init__(self) -> None:
        self.conn = None
    
    def connect(self) -> None:
        self.conn = Redis(host='localhost', port=6379, db=0)

    def get_connection(self) -> Redis:
        if self.conn is None:
            self.connect()
        return self.conn
    
redis_connection = RedisConnection()
