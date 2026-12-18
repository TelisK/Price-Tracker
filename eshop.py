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

        