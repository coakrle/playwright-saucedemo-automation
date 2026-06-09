from pages.login_page import LoginPage

def test_invalid_login(page):
    login = LoginPage(page)

    login.open()
    login.login("wrong_user", "wrong_pass")

    assert login.get_error().is_visible()