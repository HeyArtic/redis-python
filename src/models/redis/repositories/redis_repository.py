from redis import Redis
from src.models.redis.repositories.interface.redis_repository_interface import RedisRepositoryInterface

class RedisRepository(RedisRepositoryInterface):
    def __init__(self, conn: Redis) -> None:
        self.redis_conn = conn

    def insert(self, key: str, value: str, expire: int = None) -> None:
        self.redis_conn.set(key, value, ex=expire)

    def get_key(self, key: str) -> str:
        value = self.redis_conn.get(key)
        if value is not None:
            return value.decode("utf-8")
        return None

    def insert_hash(self, hash_name: str, field: str, value: any, expire: int = None) -> None:
        self.redis_conn.hset(hash_name, field, value)
        if expire is not None:
            self.redis_conn.expire(hash_name, expire)


    def get_hash(self, hash_name: str, field: str) -> str:
        value = self.redis_conn.hget(hash_name, field)
        if value is not None:
            return value.decode("utf-8")
        return None