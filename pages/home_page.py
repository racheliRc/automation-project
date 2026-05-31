class HomePage:
    def __init__(self, page):
        self.page = page

    def click_signup(self):
        self.page.locator('[data-test-id="homeHeader-openSignUp"]').click()       
   
    def enter_address(self, address):
       self.page.locator('#homePage_SelectAddress').fill(address)
    def select_address(self, address):
        self.page.locator('li:has-text("רחבת יוני"), אופקים').click()
