class LoginPage:
    def __init__(self, page):
        self.page = page

        self.username = '[data-test="username"]'
        self.password = '[data-test="password"]'
        self.login_btn = '[data-test="login-button"]'
        self.error = '[data-test="error"]'

    def open(self):
        self.page.goto("https://www.saucedemo.com")

    def login(self, user, passw):
        self.page.fill(self.username, user)
        self.page.fill(self.password, passw)
        self.page.click(self.login_btn)

    def get_error(self):
        return self.page.locator(self.error)