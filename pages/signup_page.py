from playwright.sync_api import expect


class SignupPage:
    def __init__(self, page):
        self.page = page

    def enter_username(self, username):
        self.page.locator('input[name="fullName"]').fill(username)

    def enter_email(self, email):
        self.page.locator('input[name="email"]').fill(email)

    def enter_phone(self, cellPhone):
        self.page.locator('input[name="cellPhone"]').fill(cellPhone)

    def agree_terms(self):
        self.page.locator('#agreeToTerms').check()

    def click_signup(self):
        self.page.locator('button[type="submit"]').click()

    def expect_signup_modal(self):
        expect(self.page.locator('#modal-title')).to_be_visible()
