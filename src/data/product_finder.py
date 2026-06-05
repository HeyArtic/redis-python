from src.models.redis.repositories.interface.redis_repository_interface import RedisRepositoryInterface
from src.models.sqlite.repositories.interface.products_repository_interface import ProductsRepositoryInterface
from src.http_types.http_request import HttpRequest
from src.http_types.http_response import HttpResponse

class ProductFinder:
    def __init__(self, redis_repo: RedisRepositoryInterface, product_repo: ProductsRepositoryInterface) -> None:
        self.redis_repo = redis_repo
        self.product_repo = product_repo

    def find_by_name(self, http_request: HttpRequest) -> HttpResponse:
        product_name = http_request.params.get('name')
        product = self.__find_in_cache(product_name)
        if not product:
            product = self.__find_in_sql(product_name)
            self.__insert_in_cache(product)

        return self.__format_response(product)
    
    def __find_in_cache(self, product_name: str) -> tuple:
        product_info =self.redis_repo.get_key(product_name)
        if product_info:
            product_list = product_info.split(',')
            return (0, product_name, product_list[0], product_list[1])
        
        return None
    
    def __find_in_sql(self, product_name: str) -> tuple:
        product = self.product_repo.find_product_by_name(product_name)
        if not product:
            raise Exception("Product not found")
        
        return product
    
    def __insert_in_cache(self, product: tuple) -> None:
        product_name = product[1]
        value = f"{product[2]},{product[3]}"
        self.redis_repo.insert(product_name, value, ex=60)

    def __format_response(self, product: tuple) -> HttpResponse:
        return HttpResponse(
            status_code=200,
            body={
                "type": "product",
                "count": 1,
                "attributes": {
                    "name": product[1],
                    "price": product[2],
                    "quantity": product[3]
                }
            }
        )
