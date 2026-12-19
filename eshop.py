from playwright.sync_api import sync_playwright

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
            price = float(price[0])
    
            result.append({'name':name, 'price':price, 'url':url})
