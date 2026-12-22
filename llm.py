from pydantic import BaseModel, Field
from eshop import eshop_search
from plaisio import plaisio_search

class ProductInfo(BaseModel):
    store:str = Field(description='The name of the store')
    url:str = Field(description='The url of the product')
    name:str = Field(description='The name of the product')
    price:str = Field(description='The price of the product')

eshop_results = eshop_search('iphone 17 256b')
plaisio_results = plaisio_search('iphone 17 256b')

all_results = eshop_results + plaisio_results

products = [ProductInfo(**result) for result in all_results ]

print(products)

# if __name__ == '__main__':

#     eshop_results = eshop_search('iphone 17 256b')
#     plaisio_results = plaisio_search('iphone 17 256b')