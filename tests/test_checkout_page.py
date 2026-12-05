from playwright.sync_api import Page, expect
import pytest
from pages.InventoryPage import InventoryPage
from pages.LoginPage import LoginPage
from utils.utils import get_csv_data


def login(page):
    login_page = LoginPage(page)
    login_page.login("standard_user", "secret_sauce")
    login_page.is_home_page_title_visible()


@pytest.mark.parametrize(
    "first_name, last_name, postal_code, expected_error",
    get_csv_data("./test_data/checkoutInfo.csv"),
)
def test_checkout_info(
    page: Page, first_name, last_name, postal_code, expected_error
) -> None:
    login(page)
    inventory_page = InventoryPage(page)
    added_item1 = inventory_page.add_item(0)
    added_item2 = inventory_page.add_item(1)

    cart_page = inventory_page.go_to_cart()
    data_item1 = cart_page.item_data(0)
    data_item2 = cart_page.item_data(1)

    assert added_item1 == data_item1
    assert added_item2 == data_item2

    cart_page.is_checkout_button_visible()
    cart_page.is_continue_shopping_button_visible()

    checkout_info = cart_page.go_to_checkout_info()

    checkout_info.is_page_elements_visible()

    checkout_info.fill_info(first_name, last_name, postal_code)

    checkout_info.click_continue_button()

    if expected_error:
        expect(checkout_info.get_error_message()).to_contain_text(expected_error)


def test_overview(page: Page) -> None:
    login(page)
    inventory_page = InventoryPage(page)
    added_item1 = inventory_page.add_item(0)
    added_item2 = inventory_page.add_item(1)

    cart_page = inventory_page.go_to_cart()
    cart_item1 = cart_page.item_data(0)
    cart_item2 = cart_page.item_data(1)

    assert added_item1 == cart_item1
    assert added_item2 == cart_item2

    cart_page.is_checkout_button_visible()
    cart_page.is_continue_shopping_button_visible()

    checkout_info = cart_page.go_to_checkout_info()

    checkout_info.is_page_elements_visible()

    checkout_info.fill_info("Ali", "Hasan", "000")

    checkout_overview = checkout_info.go_to_overview()

    checkout_overview.is_page_elements_visible()

    overview_item1 = checkout_overview.item_data(0)
    overview_item2 = checkout_overview.item_data(1)

    assert cart_item1 == overview_item1
    assert cart_item2 == overview_item2

    overview_item1_amount = checkout_overview.get_item_amount(overview_item1["price"])

    overview_item2_amount = checkout_overview.get_item_amount(overview_item2["price"])

    overview_items_amount = overview_item1_amount + overview_item2_amount
    subtotal_value = checkout_overview.get_subtotal_value()

    assert round(overview_items_amount, 2) == subtotal_value

    tax_value = checkout_overview.get_tax_value()
    total_value = checkout_overview.get_total_value()

    assert round(subtotal_value + tax_value, 2) == total_value
    
def test_complete(page: Page) -> None:
    
    login(page)
    inventory_page = InventoryPage(page)
    added_item1 = inventory_page.add_item(0)
    added_item2 = inventory_page.add_item(1)

    cart_page = inventory_page.go_to_cart()
    cart_item1 = cart_page.item_data(0)
    cart_item2 = cart_page.item_data(1)

    assert added_item1 == cart_item1
    assert added_item2 == cart_item2

    cart_page.is_checkout_button_visible()
    cart_page.is_continue_shopping_button_visible()

    checkout_info = cart_page.go_to_checkout_info()

    checkout_info.is_page_elements_visible()

    checkout_info.fill_info("Ali", "Hasan", "000")

    checkout_overview = checkout_info.go_to_overview()

    checkout_overview.is_page_elements_visible()

    overview_item1 = checkout_overview.item_data(0)
    overview_item2 = checkout_overview.item_data(1)

    assert cart_item1 == overview_item1
    assert cart_item2 == overview_item2

    overview_item1_amount = checkout_overview.get_item_amount(overview_item1["price"])

    overview_item2_amount = checkout_overview.get_item_amount(overview_item2["price"])

    overview_items_amount = overview_item1_amount + overview_item2_amount
    subtotal_value = checkout_overview.get_subtotal_value()

    assert round(overview_items_amount, 2) == subtotal_value

    tax_value = checkout_overview.get_tax_value()
    total_value = checkout_overview.get_total_value()

    assert round(subtotal_value + tax_value, 2) == total_value
    
    checkout_complete = checkout_overview.click_finish_button()
    checkout_complete.is_page_elements_visible()
    checkout_complete.download_order_pdf()
    inventory_page = checkout_complete.click_back_to_home_button()
    
