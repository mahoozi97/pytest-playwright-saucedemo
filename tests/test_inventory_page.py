from playwright.sync_api import Page
from pages.InventoryPage import InventoryPage
from pages.LoginPage import LoginPage


def login(page):
    login_page = LoginPage(page)
    login_page.login("standard_user", "secret_sauce")
    login_page.is_home_page_title_visible()


def test_add_remove_items(page: Page) -> None:
    login(page)
    inventory_page = InventoryPage(page)
    inventory_page.is_cart_badge_hidden()
    inventory_page.manage_cart_items(0, 1)


def test_sort_name_z_to_a(page: Page) -> None:
    login(page)
    inventory_page = InventoryPage(page)
    actual_names = inventory_page.sort_name_z_to_a()
    assert actual_names == sorted(actual_names, reverse=True)


def test_sort_price_low_to_high(page: Page) -> None:
    login(page)
    inventory_page = InventoryPage(page)
    actual_prices = inventory_page.sort_price_low_to_high()
    assert actual_prices == sorted(actual_prices)
