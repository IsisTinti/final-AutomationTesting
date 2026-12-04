
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.checkout_page import CheckoutPage


def test_complete_purchase(driver):

    # Iniciar sesión
    login_page = LoginPage(driver)
    login_page.open_login_page()
    login_page.login("standard_user", "secret_sauce")

    # Agregar producto y abrir carrito
    inventory_page = InventoryPage(driver)
    inventory_page.add_product_to_cart()
    print(
    "Contador del carrito:",
    driver.find_element(
        "class name",
        "shopping_cart_badge"
    ).text
)
    inventory_page.open_cart()
    print("URL actual:", driver.current_url)

    print("Productos en el carrito:",
      len(driver.find_elements("class name", "cart_item")))

    print("Botones disponibles:",
      [button.text for button in driver.find_elements("tag name", "button")])
    print("URL actual:", driver.current_url)
    print("Título:", driver.title)
    driver.save_screenshot("screenshots/debug_cart.png")


    # Iniciar checkout
    checkout_page = CheckoutPage(driver)
    checkout_page.start_checkout()

    # Completar información del cliente
    checkout_page.fill_customer_information(
        "Isis",
        "Tinti",
        "1824"
    )

    checkout_page.continue_checkout()

    # Finalizar compra
    checkout_page.finish_checkout()

    # Validar confirmación
    assert checkout_page.get_confirmation_message() == "Thank you for your order!"
