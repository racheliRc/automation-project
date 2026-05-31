class ProductPage:
    def __init__(self, page):
        self.page = page

    def choose_category(self):
        self.page.locator('[data-test-id="cuisineItem"]').nth(2).click()
