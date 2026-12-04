
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


def test_complete_purchase(driver):

    # 1. Iniciar sesión
    login_page = LoginPage(driver)
    login_page.open_login_page()
    login_page.login("standard_user", "secret_sauce")

    # 2. Agregar producto al carrito
    inventory_page = InventoryPage(driver)
    inventory_page.add_product_to_cart()

    # Esperar a que aparezca el contador del carrito
    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(
            (By.CLASS_NAME, "shopping_cart_badge")
        )
    )

    # Verificar que se haya agregado un producto
    badge = driver.find_element(
        By.CLASS_NAME,
        "shopping_cart_badge"
    )
    assert badge.text == "1"

    # 3. Abrir carrito
    inventory_page.open_cart()

    # Esperar a que cargue la página del carrito
    WebDriverWait(driver, 10).until(
        EC.url_contains("cart.html")
    )

    # Esperar a que el producto aparezca en el carrito
    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(
            (By.CLASS_NAME, "cart_item")
        )
    )

    cart_page = CartPage(driver)
    assert cart_page.get_cart_items_count() == 1

    # 4. Iniciar checkout
    checkout_page = CheckoutPage(driver)
    checkout_page.start_checkout()

    # 5. Completar información del cliente
    checkout_page.fill_customer_information(
        "Isis",
        "Tinti",
        "1824"
    )

    checkout_page.continue_checkout()

    # 6. Finalizar compra
    checkout_page.finish_checkout()

    # 7. Validar confirmación
    assert (
        checkout_page.get_confirmation_message()
        == "Thank you for your order!"
    )
