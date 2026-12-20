from playwright.sync_api import sync_playwright

def plaisio_search(name:str):
    '''Looks for the product on www.plaisio.gr'''

    with sync_playwright() as p:

        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        page.goto(f'https://www.plaisio.gr/search?query={name}')
        page.wait_for_load_state("domcontentloaded")

        products = page.locator('[data-test="ProductPortrait"]')

        result = []
        for i in range(products.count()):
            product = products.nth(i)

            name = product.locator('[data-test="productName"]').inner_text()
            from_price = product.locator('[data-test="fromPrice"]').inner_text()

            if from_price and from_price.strip():
                from_price = from_price.split('€')
                from_price = from_price[0]
            else:
                from_price = None

            price = product.locator('[data-test="price"]').inner_text().split('€')
            price = price[0]

            url = product.locator('[data-test="productName"] a').get_attribute("href")
            url = f'www.plaisio.gr{url}'

            result.append(
                {'name':name,
                'from_price':from_price if from_price else None,
                'price':price,
                'url':url
                }
            )
    print(result)
        


if __name__ == '__main__':
    plaisio_search('Apple MacBook Neo Blush Laptop 13" Retina')