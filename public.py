from playwright.sync_api import sync_playwright
from decimal import Decimal

price: Decimal | None = None


def public_search(name:str):
    '''Looks for the product on www.public.gr'''

    processed_name = '%20'.join(name.split())

    with sync_playwright() as p:

        browser = p.firefox.launch(headless=True)
        page = browser.new_page()

        page.goto(f'https://www.public.gr/search?q={processed_name}')
        page.wait_for_load_state("domcontentloaded")
        page.wait_for_timeout(5000)

        products = page.locator('.product-tile-container')

        result = []
        for product in products.all():
            name = product.locator('.product-info a').inner_text()

            raw_url = product.locator('.product-info a').get_attribute('href')
            url = 'https://www.public.gr' + raw_url
            
            price = product.locator('.text-pdp-primary').inner_text()

            result.append({
                'store':'public',
                'name':name,
                'price':price,
                'url':url
            })

    print(result)
    print(len(result))
    return result



if __name__ == '__main__':
    # public_search('thinkbook 14')
    public_search('iphone 18 pro 512')