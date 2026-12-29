from pydantic import BaseModel, Field
from eshop import eshop_search
from plaisio import plaisio_search
from kotsovolos import kotsovolos_search
from public import public_search
#llm
from langchain_core.prompts import PromptTemplate
from langchain_ollama import ChatOllama
from langchain_google_genai import ChatGoogleGenerativeAI
#parser
from langchain_core.output_parsers import PydanticOutputParser
import os
from dotenv import load_dotenv

load_dotenv()


class ProductInfo(BaseModel):
    store:str = Field(description='The name of the store')
    url:str = Field(description='The url of the product')
    name:str = Field(description='The name of the product')
    price:str = Field(description='The price of the product')


# Output structure
class ProductObject(BaseModel):
    store:str = Field(description='The name of the store')
    price:str = Field(description='The price of the product')
    url:str = Field(description='The url of the product')

class ModelObject(BaseModel):
    model_name : str = Field(description='Name of the model of the product.')
    products : list[ProductObject]

class Results(BaseModel):
    products : list[ModelObject]



def llm_search(query:str, results:list[dict]):
    '''
    The products are categorized by the llm based on the common model.

    Returns all the categorized data with all the information we need.
    '''

    products = [ProductInfo(**result) for result in results ]

    parser = PydanticOutputParser(
        pydantic_object=Results
    )

    prompt = PromptTemplate(

        template='''
        User is searching for {query}.
        The results are: {products}.

        We need the EXACT model user is searching for.
        We need to know the stores which it is available.

        Pack them together at the form:
        {{
            'model': {{
                'store1': {{
                    'price': price,
                    'url': url
                }},
                'store2': {{
                    'price': price,
                    'url': url
                }}
            }}
        }}

        You can show the rest of the results at the same form.
        If there are more than one put them together at the same form.
        If there is one, on its own at the same form.

        If two products have different manufacturer model codes, NEVER group them together, even if they have similar names or specifications.
        Never assign a product to a model group unless its original name or URL supports that exact model.
        
        Return the results in the following format:

        {format_instructions}
    ''',
        

    input_variables=['query', 'products'],
    partial_variables={
    'format_instructions': parser.get_format_instructions()
    }
    )

    # model = ChatOllama(
    #     model="gemma4:e4b",
    #     base_url="http://10.0.1.215:11434",
    #     reasoning=False,
    #     temperature=0,
    # )

    model = ChatGoogleGenerativeAI(temperature=0, model='gemini-helium',
                                   api_key=os.environ.get('GOOGLE_API_KEY'))

    chain = prompt | model | parser

    response = chain.invoke({'query':query, 'products':products})
    print('-'*40)
    print(response.products)
    return response.products


# curl -N "http://localhost:8000/search?product=iphone"

# if __name__ == '__main__':
#     query = 'BOSCH WUU28T02GR 9KG'
#     llm_search(query)

#     result

#     eshop results 1
# plaisio results 3
# kotsovolos results 2
# public results 3
# ----------------------------------------
# [ModelObject(model_name='BOSCH WUU28T02GR', products=[ProductObject(store='eshop', 
# price='519.00', url='https://www.e-shop.gr/plyntirio-royxon-bosch-wuu28t02gr-9kg-1400-strofon-p-HAP.173547'), 
# ProductObject(store='plaisio', price='599,00', 
# url='https://www.plaisio.gr/product/megales-oikiakes-siskeves/plisi-stegnoma-rouxon/plintiria-rouxon/bosch-wuu28t02gr-plintirio-rouxon-9-comma-00-kg_4475852'), 
# ProductObject(store='kotsovolos', price='599.99', url='https://www.kotsovolos.gr/household-appliances/washing-machines/washing-machines/302370-πλυντηριο-9κ-bosch-wuu28t02gr')]), 
# ModelObject(model_name='BOSCH WUU28T08GR', products=[ProductObject(store='plaisio', price='549,00', 
# url='https://www.plaisio.gr/product/megales-oikiakes-siskeves/plisi-stegnoma-rouxon/plintiria-rouxon/bosch-wuu28t08gr-plintirio-rouxon-8-comma-00-kg_4133056')]), 
# ModelObject(model_name='BOSCH WGE03400GR', products=[ProductObject(store='plaisio', price='449,00', 
# url='https://www.plaisio.gr/product/megales-oikiakes-siskeves/plisi-stegnoma-rouxon/plintiria-rouxon/bosch-wge03400gr-plintirio-rouxon-8-comma-00-kg_4582217')]), 
# ModelObject(model_name='BOSCH WGG042L9GR', products=[ProductObject(store='kotsovolos', price='619.00', 
# url='https://www.kotsovolos.gr/household-appliances/washing-machines/washing-machines/285104-bosch-wgg042l9gr')]), 
# ModelObject(model_name='BOSCH WGG244ZXGR', products=[ProductObject(store='public', price='519,00€', 
# url='https://www.public.gr/product/oikiakes-syskeyes/plysimo-stegnwma/plyntiria-rouxwn/bosch-wgg244zxgr-9-kg-1400-strofes-inox-pluntirio-rouxon/1919796')]), 
# ModelObject(model_name='BOSCH WGG244ZPGR', products=[ProductObject(store='public', price='529,00€', 
# url='https://www.public.gr/product/oikiakes-syskeyes/plysimo-stegnwma/plyntiria-rouxwn/bosch-wgg244zpgr-9-kg-1400-strofes-leuko-pluntirio-rouxon/1914801')]), 
# ModelObject(model_name='BOSCH WGB24409GR', products=[ProductObject(store='public', price='899,00€', 
# url='https://www.public.gr/product/oikiakes-syskeyes/plysimo-stegnwma/plyntiria-rouxwn/bosch-wgb24409gr-9-kg-1400-strofes-leuko-me-wi-fi-pluntirio-rouxon/1819943')])]