import pytest

from pages.login_page import LoginPage
from config.config import USERS, INVALID_PASSWORD


@pytest.mark.smoke
def test_valid_login_navigates_to_inventory(driver):
    login_page = LoginPage(driver).load()
    login_page.login(USERS["standard"]["username"], USERS["standard"]["password"])

    assert "inventory" in driver.current_url


def test_locked_out_user_sees_error(driver):
    login_page = LoginPage(driver).load()
    login_page.login(USERS["locked_out"]["username"], USERS["locked_out"]["password"])

    assert "locked out" in login_page.get_error_message().lower()
    assert login_page.is_on_login_page()


def test_invalid_password_shows_error(driver):
    login_page = LoginPage(driver).load()
    login_page.login(USERS["standard"]["username"], INVALID_PASSWORD)

    assert "do not match" in login_page.get_error_message().lower()


@pytest.mark.parametrize(
    "username,password,expected_fragment",
    [
        ("", "secret_sauce", "username is required"),
        ("standard_user", "", "password is required"),
        ("", "", "username is required"),
    ],
)
def test_empty_field_validation(driver, username, password, expected_fragment):
    login_page = LoginPage(driver).load()
    login_page.login(username, password)

    assert expected_fragment in login_page.get_error_message().lower()
