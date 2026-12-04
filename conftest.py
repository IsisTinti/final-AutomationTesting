
import pytest
import os
from datetime import datetime
from selenium import webdriver
from pytest_html import extras


@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()

    yield driver

    driver.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):

    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:

        driver = item.funcargs.get("driver")

        if driver:
            os.makedirs("screenshots", exist_ok=True)

            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            test_name = item.name.replace("/", "_")

            screenshot_path = (
                f"screenshots/{test_name}_{timestamp}.png"
            )

            driver.save_screenshot(screenshot_path)

            print(f"\nScreenshot saved: {screenshot_path}")

            if hasattr(report, "extras"):
                report.extras.append(
                    extras.image(
                        screenshot_path,
                        name="Screenshot"
                    )
                )
            else:
                report.extras = [
                    extras.image(
                        screenshot_path,
                        name="Screenshot"
                    )
                ]
