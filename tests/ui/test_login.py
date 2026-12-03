from pages.login_page import LoginPage
def test_login_with_invalid_password(driver):

    login_page = LoginPage(driver)

    login_page.open_login_page()

    login_page.login(
        "standard_user",
        "wrong_password"
    )

    error_message = login_page.get_error_message()

    assert "Username and password do not match" in error_message

def test_successful_login(driver):

    login_page = LoginPage(driver)

    login_page.open_login_page()

    login_page.login(
        "standard_user",
        "secret_sauce"
    )

    assert driver.current_url.endswith("/inventory.html")

    