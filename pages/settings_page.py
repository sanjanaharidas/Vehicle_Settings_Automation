
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from logger_config import logger


class SettingsPage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        logger.info("Settings page initialized")

    # Locators
    TSA_TOGGLE = (By.ID, "tsa-toggle")
    DOME_TOGGLE = (By.ID, "dome-toggle")
    SAVE_BUTTON = (By.ID, "save-button")
    STATUS_MESSAGE = (By.ID, "status-message")

    def enable_tsa(self):
        tsa = self.wait.until(
            EC.element_to_be_clickable(self.TSA_TOGGLE)
        )

        if not tsa.is_selected():
            tsa.click()

        logger.info("Traffic Sign Assist enabled")

    def is_tsa_enabled(self):
        tsa = self.wait.until(
            EC.presence_of_element_located(self.TSA_TOGGLE)
        )

        return tsa.is_selected()

    def enable_dome_light(self):
        dome = self.wait.until(
            EC.element_to_be_clickable(self.DOME_TOGGLE)
        )

        if not dome.is_selected():
            dome.click()

        logger.info("Rear Dome Light enabled")

    def is_dome_light_enabled(self):
        dome = self.wait.until(
            EC.presence_of_element_located(self.DOME_TOGGLE)
        )

        return dome.is_selected()

    def save_settings(self):
        button = self.wait.until(
            EC.element_to_be_clickable(self.SAVE_BUTTON)
        )

        button.click()

        logger.info("Save Settings button clicked")

    def get_status_message(self):
        message = self.wait.until(
            EC.visibility_of_element_located(self.STATUS_MESSAGE)
        )

        return message.text

    def set_tsa_state(self, enabled):
        tsa = self.wait.until(
            EC.element_to_be_clickable(self.TSA_TOGGLE)
        )

        if tsa.is_selected() != enabled:
            tsa.click()

        logger.info(f"TSA state set to {enabled}")

    def set_dome_light_state(self, enabled):
        dome = self.wait.until(
            EC.element_to_be_clickable(self.DOME_TOGGLE)
        )

        if dome.is_selected() != enabled:
            dome.click()

        logger.info(f"Rear Dome Light state set to {enabled}")
