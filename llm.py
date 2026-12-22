from pydantic import BaseModel, Field
from eshop import eshop_search
from plaisio import plaisio_search
#llm
from langchain_core.prompts import PromptTemplate
from langchain_ollama import ChatOllama

class ProductInfo(BaseModel):
    store:str = Field(description='The name of the store')
    url:str = Field(description='The url of the product')
    name:str = Field(description='The name of the product')
    price:str = Field(description='The price of the product')

query = 'BOSCH WUU28T02GR 9KG'
# query = 'SAMSUNG GALAXY S26 FE 128GB 8GB 5G'

eshop_results = eshop_search(query)
print('eshop results', len(eshop_results))
plaisio_results = plaisio_search(query)
print('plaisio results', len(plaisio_results))
all_results = eshop_results + plaisio_results

products = [ProductInfo(**result) for result in all_results ]

print(products)
print('-'*40)
print(len(products))


prompt = PromptTemplate(
    template='''
    User is searching for {query}.
    The results are: {products}.

    Examine all the results.
    If the name, model, specs are not correct you reject.
    Don't select only one product.
    Don't reject color options.
    If there are different colors you can use:
        Parent product -> colors -> store listings

    Categorize products by model and storage.

    Use only the available information, no need to 
    make up your own information.

    Keep the original url, name, and price.
    
''',
input_variables=['query', 'products']
)

model = ChatOllama(
    model='qwen2.5:1.5b',
    temperature=0
)

chain = prompt | model

response = chain.invoke({'query':query, 'products':products})
print('-'*40)
print(response)