from playwright.sync_api import Page, expect

from pages.CheckoutCompletePage import CheckoutCompletePage


class CheckoutOverviewPage:
    def __init__(self, page: Page):
        self.page = page
        self.page_title = page.locator('[data-test="title"]')
        self.overview_list = page.locator('[data-test="cart-list"]')
        self.overview_item = page.locator('[data-test="inventory-item"]')
        self.item_name = page.locator('[data-test="inventory-item-name"]')
        self.item_price = page.locator('[data-test="inventory-item-price"]')
        self.payment_info = page.locator('[data-test="payment-info-value"]')
        self.shipping_value = page.locator('[data-test="shipping-info-value"]')
        self.subtotal_lable = page.locator('[data-test="subtotal-label"]')
        self.tax_lable = page.locator('[data-test="tax-label"]')
        self.total_lable = page.locator('[data-test="total-label"]')
        self.finish_button = page.locator('[data-test="finish"]')
        self.cancel_button = page.locator('[data-test="cancel"]')

    def is_page_elements_visible(self):
        expect(self.page_title).to_be_visible()
        expect(self.overview_list).to_be_visible()
        expect(self.payment_info).to_be_visible()
        expect(self.shipping_value).to_be_visible()
        expect(self.subtotal_lable).to_be_visible()
        expect(self.tax_lable).to_be_visible()
        expect(self.total_lable).to_be_visible()
        expect(self.finish_button).to_be_visible()
        expect(self.cancel_button).to_be_visible()

    def item_data(self, index):
        expect(self.overview_list).to_be_visible()
        selected_item = self.overview_item.nth(index)

        name = selected_item.locator(self.item_name)
        price = selected_item.locator(self.item_price)

        expect(name).to_be_visible()
        expect(price).to_be_visible()

        return {"name": name.inner_text().strip(), "price": price.inner_text().strip()}

    def get_item_amount(self, text: str):
        amount = text.strip()[1:]
        return float(amount)

    def get_subtotal_value(self):
        expect(self.subtotal_lable).to_be_visible()
        text = self.subtotal_lable.inner_text().strip()
        dollar_index = text.index("$")
        subtotal_value = text[dollar_index + 1 :]
        return float(subtotal_value)

    def get_tax_value(self):
        expect(self.tax_lable).to_be_visible()
        text = self.tax_lable.inner_text().strip()
        dollar_index = text.index("$")
        tax_value = text[dollar_index + 1 :]
        return float(tax_value)

    def get_total_value(self):
        expect(self.total_lable).to_be_visible()
        text = self.total_lable.inner_text().strip()
        dollar_index = text.index("$")
        total_value = text[dollar_index + 1 :]
        return float(total_value)

    def click_cancel_button(self):
        expect(self.cancel_button).to_be_visible()
        self.cancel_button.click()

    def click_finish_button(self) -> "CheckoutCompletePage":
        expect(self.finish_button).to_be_visible()
        self.finish_button.click()
        return CheckoutCompletePage(self.page)
