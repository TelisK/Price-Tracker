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


def price_format_correction(price):
    '''Removes € symbol, clears and returns Decimal number.'''
    price = price.strip(' €')

    new_price = ''
    for p in price:
        if p == '.' or p == ' ':
            continue
        elif p == ',':
            p = '.'
            new_price += p
        else:
            new_price += p


        final_price = Decimal(new_price)

    return final_price


def public_product(name:str, url:str):
    '''Analyses the data from the product page.'''

    with sync_playwright() as p:
    
        browser = p.firefox.launch(headless=True)
        page = browser.new_page()
        page.goto(url)
        page.wait_for_load_state("domcontentloaded")
        page.wait_for_timeout(5000)


        availability = page.locator(
            '.rating-availability-container [data-testid="text-availability-info"]'
        ).inner_text()

        raw_price = page.locator('.price .sale-price').inner_text()
        price = price_format_correction(raw_price)

        if 'Μη Διαθέσιμο' in availability:
            price = None

        result = {'name':name, 'url':url, 'availability':availability, 'price':price}

        print(result)
        return result

if __name__ == '__main__':
    # public_search('thinkbook 14')
    # public_search('iphone 18 pro 512')

    # public_product('aa', 'https://www.public.gr/product/tilefonia/kinita-smartphones/apple-iphone-18-pro-512gb--glacier/2156486')
    public_product('aa', 'https://www.public.gr/product/computers-and-software/laptops/lenovo-thinkbook-16-g8-ial-16-fhd-ips-intel-core-ultra-5-135h16gb512gb-ssdarc-graphicswin11pro-laptop/2153760')
    # public_product('aa', 'https://www.public.gr/product/books/paidika/gia-toys-goneis/aksies/to-staurodromi-tis-kardias-mou/1080449?srsltid=AY6E960HQTW_WIBNLxJX7t5c_IxBprqSiTxwabfTwe68yyCiXQqnM6y_') # μή διαθέσιμο