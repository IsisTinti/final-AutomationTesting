import json
import pytest
from utils.logger import logger

from pathlib import Path
from pages.login_page import LoginPage


# Leer los datos externos
data_path = Path(__file__).resolve().parents[2] / "data" / "login_data.json"

with open(data_path, "r", encoding="utf-8") as file:
    login_data = json.load(file)


def test_successful_login(driver):

    login_page = LoginPage(driver)

    login_page.open_login_page()

    login_page.login(
        "standard_user",
        "secret_sauce"
    )

    assert driver.current_url.endswith("/inventory.html")

def test_successful_login(driver):

    logger.info("Starting successful login test")

    login_page = LoginPage(driver)

    login_page.open_login_page()

    logger.info("Login page opened")

    login_page.login(
        "standard_user",
        "secret_sauce"
    )

    logger.info("Login credentials submitted")

    assert driver.current_url.endswith("/inventory.html")

    logger.info("Login successful")
    
@pytest.mark.parametrize("data", login_data)
def test_login_negative_scenarios(driver, data):

    login_page = LoginPage(driver)

    login_page.open_login_page()

    login_page.login(
        data["username"],
        data["password"]
    )

    error_message = login_page.get_error_message()

    assert data["expected_error"] in error_message


    