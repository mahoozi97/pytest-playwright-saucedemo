from playwright.sync_api import Page, expect


class LoginPage:
    def __init__(self, page: Page):
        self.page = page
        self.username = page.locator('[data-test="username"]')
        self.password = page.locator('[data-test="password"]')
        self.login_button = page.locator('[data-test="login-button"]')
        self.home_page_title = page.locator('[data-test="title"]')
        self.error_message = page.locator('[data-test="error"]')

    URL = "https://www.saucedemo.com/"

    def goto(self):
        self.page.goto(self.URL)

    def enter_username(self, username: str):
        self.username.fill(username)

    def enter_password(self, password: str):
        self.password.fill(password)

    def click_login_button(self):
        self.login_button.click()

    def is_home_page_title_visible(self):
        expect(self.home_page_title).to_be_visible()

    def get_error_message(self):
        return self.error_message

    def login(self, username: str, password: str):
        self.goto()
        self.enter_username(username)
        self.enter_password(password)
        self.click_login_button()
