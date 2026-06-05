from src.models.redis.repositories.interface.redis_repository_interface import RedisRepositoryInterface
from src.models.sqlite.repositories.interface.products_repository_interface import ProductsRepositoryInterface
from src.http_types.http_request import HttpRequest
from src.http_types.http_response import HttpResponse

class ProductCreator:
    def __init__(self, redis_repo: RedisRepositoryInterface, product_repo: ProductsRepositoryInterface) -> None:
        self.redis_repo = redis_repo
        self.product_repo = product_repo

    def create(self, http_request: HttpRequest) -> HttpResponse:
        name = http_request.body.get('name')
        price = http_request.body.get('price')
        quantity = http_request.body.get('quantity')
        expire = http_request.body.get('expire')

        self.__insert_product_in_sql(name, price, quantity)
        self.__insert_product_in_cache(name, price, quantity)

        return self.__format_response(name, price, quantity)


    def __insert_product_in_sql(self, name: str, price: float, quantity: int) -> None:
        self.product_repo.insert_product(name, price, quantity)

    def __insert_product_in_cache(self, name: str, price: float, quantity: int) -> None:
        value = f"{price},{quantity}"
        self.redis_repo.insert(name, value, ex=60)

    def __format_response(self, name: str, price: float, quantity: int) -> HttpResponse:
        return HttpResponse(
            status_code=201,
            body={
                "type": "product",
                "count": 1,
                "attributes": {
                    "name": name,
                    "price": price,
                    "quantity": quantity
                }
            }
        )
        