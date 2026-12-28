from playwright.sync_api import sync_playwright
from decimal import Decimal

price: Decimal | None = None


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
        

def price_format_correction(price):
    '''Removes € symbol and returns Decimal number.'''
    price = price.strip(' €')

    new_price = ''
    for p in price:
        if p == '.':
            continue
        elif p == ',':
            p = '.'
            new_price += p
        else:
            new_price += p

        final_price = Decimal(new_price)

    return final_price


def plaisio_product(name:str, url:str):
    '''Analyses the data from the product page.'''
    
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto(url)
        page.wait_for_load_state("domcontentloaded")
        page.wait_for_timeout(5000)

        availability = page.locator('[data-test="deliveryBlock"] [data-test="blockMessage"]').inner_text()

        raw_price = page.locator('[data-test="PriceB2C"] [data-test="price"]').inner_text()
        price = price_format_correction(raw_price)

        if 'Εξαντλήθηκε' in availability:
            price = None


    result = {'name':name, 'url':url, 'availability':availability, 'price':price}
    print(result)
    return result



if __name__ == '__main__':
    plaisio_product('aa', 'https://www.plaisio.gr/product/pc-perifereiaka/laptops/lenovo-thinkpad-e14-g8-laptop-14-wuxga-ips-core-5-320-16-gb-512-gb-intel-graphics-windows-11-pro_5609933')
    # plaisio_product('aa', 'https://www.plaisio.gr/product/megales-oikiakes-siskeves/plisi-stegnoma-rouxon/plintiria-rouxon/whirlpool-ffd-9479-bv-ee-plintirio-rouxon-9-comma-00-kg_4850890')
    # plaisio_product('aa', 'https://www.plaisio.gr/product/mikres-oikiakes-siskeves/kathariotita/skoupes-stick/xiaomi-skoupa-stick-epanaf-meni-g20-lite_4496272')