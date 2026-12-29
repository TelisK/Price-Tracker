from fastapi import FastAPI
from llm import llm_search

app = FastAPI()

@app.get('/search')
def search(product: str):
    '''Search of the product'''
    results = llm_search(product)

    return results
