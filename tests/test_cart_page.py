from playwright.sync_api import Page, expect

from pages.InventoryPage import InventoryPage
from pages.LoginPage import LoginPage


def login(page):
    login_page = LoginPage(page)
    login_page.login("standard_user", "secret_sauce")
    login_page.is_home_page_title_visible()


def test_cart_page(page: Page) -> None:
    login(page)
    inventory_page = InventoryPage(page)
    inventory_page.is_cart_badge_hidden()
    added_item1 = inventory_page.add_item(0)
    added_item2 = inventory_page.add_item(1)

    cart_page = inventory_page.go_to_cart()
    data_item1 = cart_page.item_data(0)
    data_item2 = cart_page.item_data(1)

    assert added_item1 == data_item1
    assert added_item2 == data_item2

    cart_page.is_checkout_button_visible()
    cart_page.is_continue_shopping_button_visible()

    cart_page.remove_item(1)

    cart_page.go_to_checkout_info()
