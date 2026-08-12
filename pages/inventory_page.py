from selenium.webdriver.common.by import By

from pages.base_page import BasePage
from config.config import DEFAULT_TIMEOUT


class InventoryPage(BasePage):
    INVENTORY_ITEM = (By.CLASS_NAME, "inventory_item")
    ITEM_NAME = (By.CLASS_NAME, "inventory_item_name")
    ITEM_PRICE = (By.CLASS_NAME, "inventory_item_price")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    CART_LINK = (By.CLASS_NAME, "shopping_cart_link")
    SORT_DROPDOWN = (By.CLASS_NAME, "product_sort_container")

    def _slug(self, item_name):
        # Converts "Sauce Labs Backpack" -> "sauce-labs-backpack" to match data-test attrs
        return item_name.lower().replace(" ", "-")

    def add_item_to_cart(self, item_name):
        locator = (By.CSS_SELECTOR, f"[data-test='add-to-cart-{self._slug(item_name)}']")
        self.click(locator)
        # Wait for the button to flip to "Remove" so the caller can trust
        # the click has actually registered before checking cart state -
        # avoids racing the badge count update.
        remove_locator = (By.CSS_SELECTOR, f"[data-test='remove-{self._slug(item_name)}']")
        self.wait.until(lambda d: d.find_element(*remove_locator))

    def remove_item_from_cart(self, item_name):
        locator = (By.CSS_SELECTOR, f"[data-test='remove-{self._slug(item_name)}']")
        self.click(locator)

    def get_cart_count(self):
        if self.is_visible(self.CART_BADGE, timeout=DEFAULT_TIMEOUT):
            return int(self.get_text(self.CART_BADGE))
        return 0

    def go_to_cart(self):
        self.click(self.CART_LINK)

    def get_item_names(self):
        return [el.text for el in self.find_all(self.ITEM_NAME)]

    def get_item_prices(self):
        prices = [el.text for el in self.find_all(self.ITEM_PRICE)]
        return [float(p.replace("$", "")) for p in prices]

    def sort_by(self, option_value):
        """option_value: one of 'az', 'za', 'lohi', 'hilo'"""
        from selenium.webdriver.support.ui import Select
        Select(self.find(self.SORT_DROPDOWN)).select_by_value(option_value)
