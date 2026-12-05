from playwright.sync_api import Page, expect

from pages.CheckoutOverviewPage import CheckoutOverviewPage


class CheckoutInfoPage:
    def __init__(self, page: Page):
        self.page = page
        self.first_name = page.locator('[data-test="firstName"]')
        self.last_name = page.locator('[data-test="lastName"]')
        self.postal_code = page.locator('[data-test="postalCode"]')
        self.error_message = page.locator('[data-test="error"]')
        self.continue_button = page.locator('[data-test="continue"]')
        self.cancel_button = page.locator('[data-test="cancel"]')

    def is_page_elements_visible(self):
        expect(self.first_name).to_be_visible()
        expect(self.last_name).to_be_visible()
        expect(self.postal_code).to_be_visible()
        expect(self.continue_button).to_be_visible()
        expect(self.cancel_button).to_be_visible()

    def enter_first_name(self, first_name: str):
        self.first_name.fill(first_name)

    def enter_last_name(self, last_name: str):
        self.last_name.fill(last_name)

    def enter_postal_code(self, postal_code: str):
        self.postal_code.fill(postal_code)

    def click_continue_button(self):
        self.continue_button.click()

    def click_cancel_button(self):
        self.cancel_button.click()

    def get_error_message(self):
        return self.error_message

    def fill_info(self, fisrt_name: str, last_name: str, postal_code: str):
        self.enter_first_name(fisrt_name)
        self.enter_last_name(last_name)
        self.enter_postal_code(postal_code)

    def go_to_overview(self) -> "CheckoutOverviewPage":
        expect(self.continue_button).to_be_visible()
        self.continue_button.click()
        return CheckoutOverviewPage(self.page)
