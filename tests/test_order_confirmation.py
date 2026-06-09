from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


def test_order_confirmation(page):
    login = LoginPage(page)
    inventory = InventoryPage(page)
    cart = CartPage(page)
    checkout = CheckoutPage(page)

    login.open()
    login.login("standard_user", "secret_sauce")

    inventory.add_backpack_to_cart()
    inventory.open_cart()

    cart.click_checkout()

    checkout.fill_customer_info(
        "Aleksandar",
        "Test",
        "11000"
    )

    checkout.continue_checkout()

    checkout.finish_checkout()

    assert checkout.get_success_message().text_content() == "Thank you for your order!"