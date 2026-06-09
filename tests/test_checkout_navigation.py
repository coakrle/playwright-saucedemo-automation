from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage


def test_checkout_navigation(page):
    login = LoginPage(page)
    inventory = InventoryPage(page)
    cart = CartPage(page)

    login.open()
    login.login("standard_user", "secret_sauce")

    inventory.add_backpack_to_cart()
    inventory.open_cart()

    assert cart.cart_contains_item()

    cart.click_checkout()

    assert "checkout-step-one" in page.url