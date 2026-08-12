import pytest

from pages.inventory_page import InventoryPage


@pytest.mark.smoke
def test_add_single_item_updates_cart_badge(logged_in_driver):
    inventory_page = InventoryPage(logged_in_driver)
    inventory_page.add_item_to_cart("Sauce Labs Backpack")

    assert inventory_page.get_cart_count() == 1


def test_add_multiple_items_updates_cart_badge(logged_in_driver):
    inventory_page = InventoryPage(logged_in_driver)
    inventory_page.add_item_to_cart("Sauce Labs Backpack")
    inventory_page.add_item_to_cart("Sauce Labs Bike Light")
    inventory_page.add_item_to_cart("Sauce Labs Bolt T-Shirt")

    assert inventory_page.get_cart_count() == 3


def test_remove_item_updates_cart_badge(logged_in_driver):
    inventory_page = InventoryPage(logged_in_driver)
    inventory_page.add_item_to_cart("Sauce Labs Backpack")
    inventory_page.add_item_to_cart("Sauce Labs Bike Light")
    inventory_page.remove_item_from_cart("Sauce Labs Backpack")

    assert inventory_page.get_cart_count() == 1


@pytest.mark.parametrize(
    "sort_option,expect_ascending",
    [
        ("lohi", True),
        ("hilo", False),
    ],
)
def test_sort_by_price(logged_in_driver, sort_option, expect_ascending):
    inventory_page = InventoryPage(logged_in_driver)
    inventory_page.sort_by(sort_option)
    prices = inventory_page.get_item_prices()

    assert prices == sorted(prices, reverse=not expect_ascending)


@pytest.mark.parametrize(
    "sort_option,expect_ascending",
    [
        ("az", True),
        ("za", False),
    ],
)
def test_sort_by_name(logged_in_driver, sort_option, expect_ascending):
    inventory_page = InventoryPage(logged_in_driver)
    inventory_page.sort_by(sort_option)
    names = inventory_page.get_item_names()

    assert names == sorted(names, reverse=not expect_ascending)
