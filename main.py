from fastapi import FastAPI, Query
from llm import llm_search
from eshop import eshop_search
from plaisio import plaisio_search
from kotsovolos import kotsovolos_search
from public import public_search
from fastapi.responses import StreamingResponse
import json
import uuid # creating searches identification

app = FastAPI()

searches = {}

@app.get('/search')
def search(product: str = Query(min_length=2, max_length=100)):
    '''Search of the product'''

    # using steps gives me the ability to present to the user results while it's still searching and processing data.
    def steps():

        all_results = []

        eshop_results = eshop_search(product)
        all_results.extend(eshop_results)
        yield f"data: {json.dumps({'count': f'e-shop: {len(eshop_results)}'})}\n\n"

        plaisio_results = plaisio_search(product)
        all_results.extend(plaisio_results)
        yield f"data: {json.dumps({'count': f'Plaisio: {len(plaisio_results)}'})}\n\n"

        kotsovolos_results = kotsovolos_search(product)
        all_results.extend(kotsovolos_results)
        yield f"data: {json.dumps({'count': f'Kotsovolos: {len(kotsovolos_results)}'})}\n\n"

        public_results = public_search(product)
        all_results.extend(public_results)
        yield f"data: {json.dumps({'count': f'Public: {len(public_results)}'})}\n\n"
        

        yield f"data: {json.dumps({'message': 'Κατηγοριοποίηση προϊόντων με AI'},ensure_ascii=False)}\n\n"

        results = llm_search(query=product, results=all_results)
        search_id=uuid.uuid4()
        searches[str(search_id)] = results

        final_results = [result.model_dump() for result in results]

        message = {
            'identifier':search_id,
            'type':'results',
            'products':final_results
        }
        yield f"data: {json.dumps(message, ensure_ascii=False)}"

    return StreamingResponse(steps(), media_type="text/event-stream")


@app.post('/selected_product')
def selected_product(identifier, model_name):

    def steps():
