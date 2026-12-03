from playwright.sync_api import Page, expect
import pytest
from pages.LoginPage import LoginPage


def get_csv_data():
    import csv

    data = []

    with open("./test_data/data.csv", newline="") as csvfile:
        reader = csv.reader(csvfile)
        for row in reader:
            data.append(row)

    return data


@pytest.mark.parametrize("username,password, expected_error", get_csv_data())
def test_example(page: Page, username, password, expected_error) -> None:
    login_page = LoginPage(page)
    login_page.login(username, password)
    

    if expected_error:
        expect(login_page.get_error_message()).to_contain_text(expected_error)
    else:
        login_page.is_home_page_title_visible()


# def test_example(page: Page) -> None:
#     page.goto("https://www.saucedemo.com/")
#     page.locator("[data-test=\"username\"]").fill("standard_user")
#     page.locator("[data-test=\"password\"]").click()
#     page.locator("[data-test=\"password\"]").fill("secret_sauce")
#     page.locator("[data-test=\"login-button\"]").click()
#     expect(page.locator("[data-test=\"title\"]")).to_be_visible()
