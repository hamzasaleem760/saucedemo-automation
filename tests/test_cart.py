from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage


def test_cart_reflects_added_items(logged_in_driver):
    inventory_page = InventoryPage(logged_in_driver)
    inventory_page.add_item_to_cart("Sauce Labs Backpack")
    inventory_page.add_item_to_cart("Sauce Labs Fleece Jacket")
    inventory_page.go_to_cart()

    cart_page = CartPage(logged_in_driver)
    cart_items = cart_page.get_cart_item_names()

    assert set(cart_items) == {"Sauce Labs Backpack", "Sauce Labs Fleece Jacket"}


def test_remove_item_from_cart_page(logged_in_driver):
    inventory_page = InventoryPage(logged_in_driver)
    inventory_page.add_item_to_cart("Sauce Labs Backpack")
    inventory_page.add_item_to_cart("Sauce Labs Onesie")
    inventory_page.go_to_cart()

    cart_page = CartPage(logged_in_driver)
    cart_page.remove_item("Sauce Labs Backpack")

    assert cart_page.get_cart_item_names() == ["Sauce Labs Onesie"]


def test_continue_shopping_returns_to_inventory(logged_in_driver):
    inventory_page = InventoryPage(logged_in_driver)
    inventory_page.add_item_to_cart("Sauce Labs Backpack")
    inventory_page.go_to_cart()

    cart_page = CartPage(logged_in_driver)
    cart_page.continue_shopping()

    assert "inventory" in logged_in_driver.current_url
