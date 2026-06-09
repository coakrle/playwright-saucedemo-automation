class InventoryPage:
    def __init__(self, page):
        self.page = page

        self.backpack_add_btn = '[data-test="add-to-cart-sauce-labs-backpack"]'
        self.shopping_cart = '[data-test="shopping-cart-link"]'

    def add_backpack_to_cart(self):
        self.page.click(self.backpack_add_btn)

    def open_cart(self):
        self.page.click(self.shopping_cart)