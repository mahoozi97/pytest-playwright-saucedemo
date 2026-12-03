from playwright.sync_api import Page
from pages.InventoryPage import InventoryPage
from pages.LoginPage import LoginPage


def test_add_remove_items(page: Page) -> None:
    login_page = LoginPage(page)
    login_page.login("standard_user", "secret_sauce")
    login_page.is_home_page_title_visible()

    inventory_page = InventoryPage(page)

    inventory_page.manage_cart_items()
    inventory_page.sort_items()
