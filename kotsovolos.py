from playwright.sync_api import sync_playwright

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


def kotsovolos_product(name:str, url:str):
    pass
        # page.screenshot(path=f'kotsovolos.png')
        # print("Current URL:", page.url)
        #     # #εμφανίζει το body μετά την αναζήτηση
        # print(page.locator("body").inner_text())
        # html = page.content()

        # with open("kotsovolos.html", "w", encoding="utf-8") as file:
        #     file.write(html)

        # products = page.locator('[data-test="ProductPortrait"]')






if __name__ == '__main__':
    print(kotsovolos_search('BOSCH WUU28T02GR 9KG'))











# https://www.kotsovolos.gr/SearchDisplay?q=galaxy%20s26&storeId=10151
# https://www.kotsovolos.gr/SearchDisplay?q=iphone%2018%20pro%20max&storeId=10151