
import os
import pytest
from selenium import webdriver

from logger_config import logger


# Browser setup and cleanup
@pytest.fixture
def browser():

    logger.info("Starting browser setup")

    options = webdriver.ChromeOptions()

    # Run Chrome in headless mode when executing through Jenkins
    if os.getenv("JENKINS_URL"):
        options.add_argument("--headless=new")
        options.add_argument("--disable-gpu")
        options.add_argument("--window-size=1920,1080")

    driver = webdriver.Chrome(options=options)

    logger.info("Chrome browser launched")

    try:
        driver.get("http://127.0.0.1:8000")
        logger.info("Vehicle Settings application opened")

        driver.maximize_window()
        logger.info("Browser window maximized")

        yield driver

    finally:
        logger.info("Closing browser")
        driver.quit()
        logger.info("Browser closed successfully")


# Capture screenshot automatically when a test fails
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):

    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:

        driver = item.funcargs.get("browser")

        if driver:
            screenshot_dir = os.path.join(
                "reports", "screenshots"
            )

            os.makedirs(
                screenshot_dir,
                exist_ok=True
            )

            screenshot_path = os.path.join(
                screenshot_dir,
                f"{item.name}.png"
            )

            driver.save_screenshot(screenshot_path)

            logger.error(f"Test failed: {item.name}")
            logger.error(
                f"Screenshot saved: {screenshot_path}"
            )
