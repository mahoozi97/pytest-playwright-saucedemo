from playwright.sync_api import Page, expect
import pytest
from pages.LoginPage import LoginPage
from tests.test_checkout_page import check_overview_and_verify


def login(page, username, password):
    login_page = LoginPage(page)
    login_page.login(username, password)
    login_page.is_home_page_title_visible()


@pytest.mark.parametrize(
    "username, password",
    [
        ("standard_user", "secret_sauce"),
        ("problem_user", "secret_sauce"),
        ("performance_glitch_user", "secret_sauce"),
        ("error_user", "secret_sauce"),
        ("visual_user", "secret_sauce"),
    ],
)
def test_complete_across_users(page: Page, username: str, password: str) -> None:
    login(page, username, password)
    checkout_overview = check_overview_and_verify(page)

    checkout_complete = checkout_overview.click_finish_button()
    checkout_complete.is_page_elements_visible()

    checkout_complete.download_order_pdf()
    inventory_page = checkout_complete.click_back_to_home_button()
    expect(inventory_page.cart_badge).to_be_hidden()
