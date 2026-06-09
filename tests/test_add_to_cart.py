from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage


def test_add_product_to_cart(page):
    login = LoginPage(page)
    inventory = InventoryPage(page)

    login.open()
    login.login("standard_user", "secret_sauce")

    inventory.add_backpack_to_cart()

    cart_badge = page.locator('[data-test="shopping-cart-badge"]')

    assert cart_badge.is_visible()
    assert cart_badge.text_content() == "1"