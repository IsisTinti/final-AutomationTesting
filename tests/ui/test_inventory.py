
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage

from pages.cart_page import CartPage


def test_remove_product_from_cart(driver):

    login_page = LoginPage(driver)
    login_page.open_login_page()

    login_page.login(
        "standard_user",
        "secret_sauce"
    )

    inventory_page = InventoryPage(driver)
    inventory_page.add_product_to_cart()
    inventory_page.remove_product_from_cart()
    inventory_page.open_cart()

    cart_page = CartPage(driver)

    assert cart_page.get_cart_items_count() == 0


def test_add_product_to_cart(driver):

    login_page = LoginPage(driver)
    login_page.open_login_page()

    login_page.login(
        "standard_user",
        "secret_sauce"
    )

    inventory_page = InventoryPage(driver)
    inventory_page.add_product_to_cart()
    inventory_page.open_cart()

    assert driver.current_url.endswith("/cart.html")

    assert driver.find_element(
        "class name", "inventory_item_name"
    ).text == "Sauce Labs Backpack"

from pages.cart_page import CartPage

