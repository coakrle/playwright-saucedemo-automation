class CartPage:
    def __init__(self, page):
        self.page = page

        self.cart_item = ".cart_item"
        self.checkout_btn = '[data-test="checkout"]'

    def cart_contains_item(self):
        return self.page.locator(self.cart_item).count() > 0

    def click_checkout(self):
        self.page.click(self.checkout_btn)