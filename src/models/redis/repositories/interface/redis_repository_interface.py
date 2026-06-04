from abc import ABC, abstractmethod

class RedisRepositoryInterface(ABC):
    @abstractmethod
    def insert(self, key: str, value: str, expire: int = None) -> None: pass

    @abstractmethod
    def get_key(self, key: str) -> str: pass

    @abstractmethod
    def insert_hash(self, hash_name: str, field: str, value: any, expire: int = None) -> None: pass

    @abstractmethod
    def get_hash(self, hash_name: str, field: str) -> str: pass