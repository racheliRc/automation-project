from pages.product_page import ProductPage
from pages.home_page import HomePage
from utils.browser_utils import get_browser, close_browser
import yaml

with open('config/config.yaml', 'r', encoding='utf-8') as f:
    config = yaml.safe_load(f)

def test_order():
    playwright, browser, context, page = get_browser()
    try:
        # enter the URL of the application
        page.goto(config['url'])
        # enter the address
        home_page = HomePage(page)
        address = config['order']['address']
        home_page.enter_address(address)
        # choose the address from the dropdown
        home_page.select_address(address)
        # click on the product
        product_page = ProductPage(page)
        product_page.click_product()
        # click on the kind of the product
       
    finally:
        close_browser(playwright, browser)