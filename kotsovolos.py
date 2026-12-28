from playwright.sync_api import sync_playwright
from decimal import Decimal

price: Decimal | None = None


def kotsovolos_search(name:str):
    '''Looks for the product on www.kotsovolos.gr'''

    processed_name = '%20'.join(name.split())

    with sync_playwright() as p:

        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        page.goto(f'https://www.kotsovolos.gr/SearchDisplay?q={processed_name}')
        page.wait_for_load_state("domcontentloaded")
        products = page.locator('#insider-search-result-page')

        items = products.locator('[data-cnstrc-item-name]')

        result = []
        for item in items.all():

            name = item.get_attribute('data-cnstrc-item-name')
            price = item.get_attribute('data-cnstrc-item-price')
            url = item.locator('a#insider-product-link').get_attribute("href")

            result.append(
                            {
                            'store':'kotsovolos', 
                            'name':name,
                            'price':price,
                            'url':url
                            })
            
    return result


def product_price(page):
    '''Removes € symbol and returns Decimal number.'''
    raw_price = page.locator('#insider-final-price-with-vat').inner_text()
    price = raw_price.strip('€')
    price = Decimal(price)

    return price
    

def kotsovolos_product(name:str, url:str):
    '''Analyses the data from the product page.'''

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto(url)
        page.wait_for_load_state("domcontentloaded")
        page.wait_for_timeout(5000)

        if page.locator('.MuiChip-label').get_by_text(
            'Άμεσα διαθέσιμο', exact=True).count() == 1:

            availability = 'Άμεσα διαθέσιμο'
            price = product_price(page)

        elif page.locator('.MuiChip-label').get_by_text(
                'Διαθέσιμο κατόπιν παραγγελίας', exact=True).count() == 1:
            
            availability = 'Διαθέσιμο κατόπιν παραγγελίας'
            price = product_price(page)

        elif page.locator('.MuiChip-label').get_by_text(
                        'Tελευταία τεμάχια', exact=True).count() == 1:
            
            availability = 'Τελευταία τεμάχια'
            price = product_price(page)

        else:

            availability = 'Μή διαθέσιμο'
            price = None
             



        result = {'name':name, 'url':url, 'availability':availability, 'price':price}

        print(result)
        return result


if __name__ == '__main__':
    # print(kotsovolos_search('BOSCH WUU28T02GR 9KG'))
    # kotsovolos_product('aa', 'https://www.kotsovolos.gr/mobile-phones-gps/mobile-phones/smartphones/340343-smartphone-samsung-s26-fe-128gb-blueber') # άμεσα διαθέσιμο
    # kotsovolos_product('aa', 'https://www.kotsovolos.gr/computing/laptop-tablet-ipad/notebook-macbook-ultrabook/223178-lenovo-v15-i7-1065g7-8gb-512gb-w10-pro') # τελευταία κομμάτια
    # kotsovolos_product('aa', 'https://www.kotsovolos.gr/mobile-phones-gps/mobile-phones/kinita-tilefona/307808-%CE%BA%CE%B9%CE%BD%CE%B7%CF%84%CE%BF-%CF%84%CE%B7%CE%BB-agm-m9f-black') # κατόπιν παραγγελίας
    kotsovolos_product('aa', 'https://www.kotsovolos.gr/computing/laptop-tablet-ipad/notebook-macbook-ultrabook/304675-nb-lenovo-thinkpad-e14-i7-1355u-24-1tb-p') # μή διαθέσιμο
    # kotsovolos_product('aa', 'https://www.kotsovolos.gr/computing/laptop-tablet-ipad/notebook-macbook-ultrabook/342707-nb-ac-prdhel-neo-18ai-u7-255hx-16-5070us')









# https://www.kotsovolos.gr/SearchDisplay?q=galaxy%20s26&storeId=10151
# https://www.kotsovolos.gr/SearchDisplay?q=iphone%2018%20pro%20max&storeId=10151