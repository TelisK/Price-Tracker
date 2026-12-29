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



def llm_search(query:str):
    '''
    Runs each shop's function to fetch the data for the product we are
    looking for.

    The results are categorized by the llm based on the common model.

    Returns all the categorized data with all the information we need.
    '''
    eshop_results = eshop_search(query)
    print('eshop results', len(eshop_results)) # εμφάνιση στο χρήστη
    plaisio_results = plaisio_search(query)
    print('plaisio results', len(plaisio_results)) # εμφάνιση στο χρήστη μέχρι το αποτέλεσμα
    kotsovolos_results = kotsovolos_search(query)
    print('kotsovolos results', len(kotsovolos_results))
    public_results = public_search(query)
    print('public results', len(public_results))
    all_results = eshop_results + plaisio_results + kotsovolos_results + public_results

    products = [ProductInfo(**result) for result in all_results ]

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


if __name__ == '__main__':
    query = 'BOSCH WUU28T02GR 9KG'
    # query = 'SAMSUNG GALAXY S26 FE 128GB 8GB 5G'
    llm_search(query)