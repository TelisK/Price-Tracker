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

            # if from_price and from_price.strip():
            #     from_price = from_price.split('€')
            #     from_price = from_price[0]
            # else:
            #     from_price = None

            price = product.locator('[data-test="price"]').inner_text().split('€')
            price = price[0]

            url = product.locator('[data-test="productName"] a').get_attribute("href")
            url = f'https://www.plaisio.gr{url}'

            result.append(
                {
                'store':'plaisio', 
                'name':name,
                # 'from_price':from_price if from_price else None,
                'price':price,
                'url':url
                }
            )
            if len(result) >= 3:
                break
            
    return result
        

def plaisio_product(name:str, url:str):
    '''Analyses the data from the product page.'''
    
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto(url)
        page.wait_for_load_state("domcontentloaded")
        page.wait_for_timeout(5000)

        availability = page.locator('[data-test="deliveryBlock"] [data-test="blockMessage"]').inner_text()

        price = page.locator('[data-test="PriceB2C"] [data-test="price"]').inner_text()

        print(availability)
        print(price)




    result = {'name':name, 'url':url, 'availability':availability, 'price':price}
    print(result)



if __name__ == '__main__':
    plaisio_product('aa', 'https://www.plaisio.gr/product/pc-perifereiaka/laptops/lenovo-thinkpad-e14-g8-laptop-14-wuxga-ips-core-5-320-16-gb-512-gb-intel-graphics-windows-11-pro_5609933')