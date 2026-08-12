import pytest

from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


def _add_item_and_reach_checkout_form(driver, item_name="Sauce Labs Backpack"):
    inventory_page = InventoryPage(driver)
    inventory_page.add_item_to_cart(item_name)
    inventory_page.go_to_cart()

    cart_page = CartPage(driver)
    cart_page.checkout()

    return CheckoutPage(driver)


@pytest.mark.smoke
def test_full_checkout_flow_completes_successfully(logged_in_driver):
    checkout_page = _add_item_and_reach_checkout_form(logged_in_driver)

    checkout_page.fill_info("Hamza", "Qureshi", "75001")
    checkout_page.continue_to_overview()
    checkout_page.finish()

    assert "thank you" in checkout_page.get_confirmation_message().lower()


def test_checkout_requires_first_name(logged_in_driver):
    checkout_page = _add_item_and_reach_checkout_form(logged_in_driver)

    checkout_page.fill_info("", "Qureshi", "75001")
    checkout_page.continue_to_overview()

    assert "first name is required" in checkout_page.get_error_message().lower()


def test_checkout_requires_last_name(logged_in_driver):
    checkout_page = _add_item_and_reach_checkout_form(logged_in_driver)

    checkout_page.fill_info("Hamza", "", "75001")
    checkout_page.continue_to_overview()

    assert "last name is required" in checkout_page.get_error_message().lower()


def test_checkout_requires_zip_code(logged_in_driver):
    checkout_page = _add_item_and_reach_checkout_form(logged_in_driver)

    checkout_page.fill_info("Hamza", "Qureshi", "")
    checkout_page.continue_to_overview()

    assert "postal code is required" in checkout_page.get_error_message().lower()
