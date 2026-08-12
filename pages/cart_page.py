from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CartPage(BasePage):
    CART_ITEM_NAME = (By.CLASS_NAME, "inventory_item_name")
    CONTINUE_SHOPPING_BUTTON = (By.ID, "continue-shopping")
    CHECKOUT_BUTTON = (By.ID, "checkout")

    def get_cart_item_names(self):
        return [el.text for el in self.find_all(self.CART_ITEM_NAME)]

    def remove_item(self, item_name):
        slug = item_name.lower().replace(" ", "-")
        self.click((By.CSS_SELECTOR, f"[data-test='remove-{slug}']"))

    def continue_shopping(self):
        self.click(self.CONTINUE_SHOPPING_BUTTON)

    def checkout(self):
        self.click(self.CHECKOUT_BUTTON)
