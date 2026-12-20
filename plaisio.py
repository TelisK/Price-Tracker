from playwright.sync_api import sync_playwright

def plaisio_search(name:str):
    '''Looks for the product on www.plaisio.gr'''

    with sync_playwright() as p:

        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        page.goto(f'https://www.plaisio.gr/search?query={name}')
        page.wait_for_load_state("domcontentloaded")

        products = page.locator('[data-test="ProductPortrait"]')

        for i in range(products.count()):
            product = products.nth(i)
            name = product.locator('[data-test="productName"]').inner_text()
            price = product.locator('[data-test="priceAndSavings"]').inner_text()

            print(f'NAME:{name}, PRICE: {price}')


if __name__ == '__main__':
    plaisio_search('iphone 17')