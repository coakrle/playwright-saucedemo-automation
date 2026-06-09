class CheckoutPage:
    def __init__(self, page):
        self.page = page

        self.first_name = '[data-test="firstName"]'
        self.last_name = '[data-test="lastName"]'
        self.postal_code = '[data-test="postalCode"]'
        self.continue_btn = '[data-test="continue"]'

    def fill_customer_info(self, first, last, zip_code):
        self.page.fill(self.first_name, first)
        self.page.fill(self.last_name, last)
        self.page.fill(self.postal_code, zip_code)

    def continue_checkout(self):
        self.page.click(self.continue_btn)

    def finish_checkout(self):
        self.page.click('[data-test="finish"]')

    def get_success_message(self):
        return self.page.locator('[data-test="complete-header"]')