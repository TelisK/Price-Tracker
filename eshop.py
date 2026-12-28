from playwright.sync_api import sync_playwright
from decimal import Decimal

price: Decimal | None = None


def eshop_search(name:str):
    '''Looks for the product on www.e-shop.gr'''

    with sync_playwright() as p:

        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        page.goto('https://www.e-shop.gr')
        search_box = page.locator('#autocompletebox')
        search_box.fill(name)

        search_box.press("Enter")
        page.wait_for_load_state("domcontentloaded")

        if not page.url.startswith('https://www.e-shop.gr/search'):

            product_name = page.locator("#web_body h1").inner_text()
            
            price = page.locator('.web-prices-v2').inner_text().split()
            price = price[0]

            result = [{'store':'eshop', 'name':product_name, 'price':price, 'url':page.url}]

            return result
            
        else:

            products = page.locator("#web_body tr").filter(
        has=page.locator("a.faint_link2")
    )

            
            result = []
            for i in range(2, products.count()): # We don't need the two first results.
                product = products.nth(i)
                name = product.inner_text()
                
                name_split = name.split('\t')
                if len(name_split) <= 2:
                    continue
        
                name = name_split[1]
        
                url = product.locator("a.faint_link2").first.get_attribute("href") # first επιστρέφει το 1ο στοιχείο.
        
                price = product.locator("td").nth(2).inner_text().split()
                price = price[0]
        
                result.append({'store':'eshop', 'name':name, 'price':price, 'url':url})

                if len(result) >= 3:
                    break
                
        return result


def eshop_product(name:str, url:str):
    '''Analyses the data from the product page.'''
    
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto(url)
        page.wait_for_load_state("domcontentloaded")

        availability = page.locator("#web_body").get_by_text(
                    "Διαθεσιμότητα:", exact=False
                )
        if availability.count() == 0:
            availability = page.locator("#web_body").get_by_text(
                            "Εξαντλημένο:", exact=False
                        )
            availability = 'Εξαντλημένο'
            price = None
        else:
            
            availability = availability.all_inner_texts()
            availability = availability[0]

            price = page.locator('.web-prices-v2').inner_text().split()
            price = Decimal(price[0])


        result = {'name':name, 'url':url, 'availability':availability, 'price':price}
       
        print(result)
        return result





if __name__ == '__main__':
    # eshop_search('BOSCH WUU28T02GR 9KG')
    eshop_product('aa', 'https://www.e-shop.gr/kinito-samsung-galaxy-s26-ultra-512gb-12gb-5g-sky-blue-p-TEL.096689')