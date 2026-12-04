
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class InventoryPage(BasePage):
    
    def add_product_to_cart(self):
        self.click(self.ADD_TO_CART_BUTTON)

    def remove_product_from_cart(self):
        self.click(self.REMOVE_BUTTON)

    def open_cart(self):
        self.click(self.SHOPPING_CART)


    ADD_TO_CART_BUTTON = (
        By.ID, "add-to-cart-sauce-labs-backpack"
    )

    SHOPPING_CART = (
        By.CLASS_NAME, "shopping_cart_link"
    )

    REMOVE_BUTTON = (
        By.ID, "remove-sauce-labs-backpack"
    )
