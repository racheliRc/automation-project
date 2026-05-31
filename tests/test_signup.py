import pytest
from pages.signup_page import SignupPage
from pages.home_page import HomePage
from utils.browser_utils import get_browser, close_browser
import yaml

with open('config/config.yaml') as f:
    config = yaml.safe_load(f)



def test_signup():
    playwright, browser, context, page = get_browser()
    try:
        # enter the URL of the application
        page.goto(config['url'])
        # click on the signup link
        home = HomePage(page)
        home.click_signup()
        # fill the signup form
        signup = SignupPage(page)
        signup.enter_username(config['user']['username'])
        signup.enter_email(config['user']['email'])
        signup.enter_phone(config['user']['phone'])
        signup.agree_terms()
        signup.click_signup()
        signup.expect_signup_modal()
    finally:
        close_browser(playwright, browser)
