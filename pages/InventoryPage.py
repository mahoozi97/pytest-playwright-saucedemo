from playwright.sync_api import Page, expect


class InventoryPage:
    def __init__(self, page: Page):
        self.page = page
        self.sort_container = page.locator('[data-test="product-sort-container"]')
        self.inventory_list = page.locator('[data-test="inventory-list"]')
        self.item = page.locator('[data-test="inventory-item-description"]')
        self.add_item1ـbutton = page.locator(
            '[data-test="add-to-cart-sauce-labs-backpack"]'
        )
        self.remove_item1_button = page.locator(
            '[data-test="remove-sauce-labs-backpack"]'
        )
        self.add_item2_button = page.locator(
            '[data-test="add-to-cart-sauce-labs-bike-light"]'
        )
        self.remove_item2_button = page.locator(
            '[data-test="remove-sauce-labs-bike-light"]'
        )

        self.shopping_cart = page.locator('[data-test="shopping-cart-link"]')
        self.cart_badge = page.locator('[data-test="shopping-cart-badge"]')

    def add_item(self, add_button, remove_button, item_count: str):
        expect(add_button).to_be_visible()
        add_button.click()
        expect(remove_button).to_be_visible()
        expect(self.cart_badge).to_have_text(item_count)

    def remove_item(self, remove_button, add_button, item_count: str):
        remove_button.click()
        expect(add_button).to_be_visible()
        expect(self.cart_badge).to_have_text(item_count)

    def manage_cart_items(self):
        expect(self.inventory_list).to_be_visible()
        expect(self.shopping_cart).to_be_visible()

        # add 1st item
        self.add_item(
            add_button=self.add_item1ـbutton,
            remove_button=self.remove_item1_button,
            item_count="1",
        )

        # add 2nd item
        self.add_item(
            add_button=self.add_item2_button,
            remove_button=self.remove_item2_button,
            item_count="2",
        )

        # remove 2nd item
        self.remove_item(
            remove_button=self.remove_item2_button,
            add_button=self.add_item2_button,
            item_count="1",
        )

    def sort_items(self):
        expect(self.sort_container).to_be_visible()
        self.sort_container.select_option("za")
        self.sort_container.select_option("lohi")


# .nth(1)
