from playwright.sync_api import Page, expect

from pages.CheckoutInfoPage import CheckoutInfoPage


class CartPage:
    def __init__(self, page: Page):
        self.page = page
        self.cart_list = page.locator('[data-test="cart-list"]')
        self.cart_item = page.locator('[data-test="inventory-item"]')
        self.item_name = page.locator('[data-test="inventory-item-name"]')
        self.item_price = page.locator('[data-test="inventory-item-price"]')
        self.continue_shopping_button = page.locator('[data-test="continue-shopping"]')
        self.checkout_button = page.locator('[data-test="checkout"]')

    def item_data(self, index):
        expect(self.cart_list).to_be_visible()
        selected_item = self.cart_item.nth(index)

        button = selected_item.locator('button[name^="remove"]')
        name = selected_item.locator(self.item_name)
        price = selected_item.locator(self.item_price)

        expect(button).to_be_visible()
        expect(name).to_be_visible()
        expect(price).to_be_visible()

        return {"name": name.inner_text().strip(), "price": price.inner_text().strip()}

    def is_checkout_button_visible(self):
        expect(self.checkout_button).to_be_visible()

    # def go_to_checkout(self):
    #     self.checkout_button.click()

    def is_continue_shopping_button_visible(self):
        expect(self.continue_shopping_button).to_be_visible()

    def go_to_shopping(self):
        self.continue_shopping_button.click()

    def remove_item(self, index):
        selected_item = self.cart_item.nth(index)
        button = selected_item.locator('button[name^="remove"]')
        expect(button).to_be_visible()
        button.click()

    def go_to_checkout_info(self) -> "CheckoutInfoPage":
        expect(self.checkout_button).to_be_visible()
        self.checkout_button.click()
        return CheckoutInfoPage(self.page)
