from playwright.sync_api import Page, expect

from pages.CartPage import CartPage
from pages.LoginPage import LoginPage


class InventoryPage:
    def __init__(self, page: Page):
        self.page = page
        self.inventory_list = page.locator('[data-test="inventory-list"]')
        self.item = page.locator('[data-test="inventory-item"]')
        self.shopping_cart = page.locator('[data-test="shopping-cart-link"]')
        self.cart_badge = page.locator('[data-test="shopping-cart-badge"]')
        self.cart_item_count = 0
        self.sort_container = page.locator('[data-test="product-sort-container"]')
        self.item_names = page.locator('[data-test="inventory-item-name"]')
        self.item_prices = page.locator('[data-test="inventory-item-price"]')
        self.menu_button = page.get_by_role("button", name="Open Menu")
        self.logout_button = page.locator('[data-test="logout-sidebar-link"]')

    def is_cart_badge_hidden(self):
        expect(self.cart_badge).to_be_hidden()

    def add_item(self, index: int):
        selected_item = self.item.nth(index)
        # CSS attribute prefix selector (^=): find <button> inside this item where name starts with "add-to-cart"
        button = selected_item.locator('button[name^="add-to-cart"]')
        expect(button).to_be_visible()
        button.click()
        expect(selected_item.locator('button[name^="remove"]')).to_be_visible()
        self.cart_item_count += 1
        expect(self.cart_badge).to_have_text(str(self.cart_item_count))

        name = selected_item.locator(self.item_names).inner_text().strip()
        price = selected_item.locator(self.item_prices).inner_text().strip()

        return {"name": name, "price": price}

    def remove_item(self, index: int):
        selected_item = self.item.nth(index)
        button = selected_item.locator('button[name^="remove"]')
        expect(button).to_be_visible()
        button.click()
        expect(selected_item.locator('button[name^="add-to-cart"]')).to_be_visible()
        self.cart_item_count -= 1
        if self.cart_item_count > 0:
            expect(self.cart_badge).to_have_text(str(self.cart_item_count))
        else:
            expect(self.cart_badge).to_be_hidden()

    def manage_cart_items(self, index: int, index1: int):
        expect(self.inventory_list).to_be_visible()
        expect(self.shopping_cart).to_be_visible()

        self.add_item(index)
        self.add_item(index1)

        self.remove_item(index)
        self.remove_item(index1)

    def sort_name_z_to_a(self):
        sort_select = self.sort_container
        expect(sort_select).to_be_visible()
        sort_select.select_option("za")

        actual_names = self.item_names.all_inner_texts()

        return actual_names

    def sort_price_low_to_high(self):
        sort_select = self.sort_container
        expect(sort_select).to_be_visible()
        sort_select.select_option("lohi")

        price_texts = self.item_prices.all_inner_texts()

        actual_prices = [float(p.replace("$", "").strip()) for p in price_texts]

        return actual_prices

    def logout(self) -> "LoginPage":
        expect(self.menu_button).to_be_visible()
        self.menu_button.click()
        expect(self.logout_button).to_be_visible()
        self.logout_button.click()
        return LoginPage(self.page)

    def go_to_cart(self) -> "CartPage":
        expect(self.shopping_cart).to_be_visible()
        self.shopping_cart.click()
        return CartPage(self.page)
