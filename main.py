from fastapi import FastAPI, Query
from llm import llm_search
from eshop import eshop_search
from plaisio import plaisio_search
from kotsovolos import kotsovolos_search
from public import public_search
from fastapi.responses import StreamingResponse

app = FastAPI()

@app.get('/search')
def search(product: str = Query(min_length=2, max_length=100)):
    '''Search of the product'''

    def steps():

        global all_results

        eshop_results = eshop_search(product)
        yield f'eshop results', len(eshop_results)

        plaisio_results = plaisio_search(product)
        yield f'plaisio results', len(plaisio_results)

        kotsovolos_results = kotsovolos_search(product)
        yield f'kotsovolos results', len(kotsovolos_results)

        public_results = public_search(product)
        yield f'public results', len(public_results)
        
        all_results = eshop_results + plaisio_results + kotsovolos_results + public_results
        yield 'Ξεκινάει κατηγοριοποίηση προιόντων με ΑΙ'

        results = llm_search(query=product, results=all_results)

    return StreamingResponse(steps(), media_type="text/event-stream"), results

@app.post('/selected_product')
def selected_product(object):
    pass
