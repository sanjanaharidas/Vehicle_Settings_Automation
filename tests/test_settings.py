
import pytest

from pages.settings_page import SettingsPage
from logger_config import logger


# Test Case 1: Verify Traffic Sign Assist is enabled
def test_tsa_enabled(browser):

    logger.info("Starting TSA enabled test")

    settings = SettingsPage(browser)

    settings.enable_tsa()

    assert settings.is_tsa_enabled()

    logger.info("TSA enabled test PASSED")


# Test Case 2: Verify Rear Dome Light is enabled
def test_rear_dome_light_enabled(browser):

    logger.info("Starting Rear Dome Light enabled test")

    settings = SettingsPage(browser)

    settings.enable_dome_light()

    assert settings.is_dome_light_enabled()

    logger.info("Rear Dome Light enabled test PASSED")


# Test Case 3: Verify both settings can be saved
def test_save_settings(browser):

    logger.info("Starting save settings test")

    settings = SettingsPage(browser)

    settings.enable_tsa()
    settings.enable_dome_light()

    settings.save_settings()

    message = settings.get_status_message()

    assert "Settings saved!" in message
    assert "TSA: ON" in message
    assert "Rear Dome Light: ON" in message

    logger.info("Both settings saved successfully")
    logger.info("Save settings test PASSED")


# Test Case 4: Verify TSA is OFF by default
def test_tsa_disabled_by_default(browser):

    logger.info("Starting TSA default OFF test")

    settings = SettingsPage(browser)

    assert not settings.is_tsa_enabled()

    logger.info("TSA is OFF by default")
    logger.info("TSA default OFF test PASSED")


# Test Case 5: Verify Rear Dome Light is OFF by default
def test_dome_light_disabled_by_default(browser):

    logger.info("Starting Rear Dome Light default OFF test")

    settings = SettingsPage(browser)

    assert not settings.is_dome_light_enabled()

    logger.info("Rear Dome Light is OFF by default")
    logger.info("Rear Dome Light default OFF test PASSED")


# Test Case 6: Verify both settings can be saved in OFF state
def test_save_settings_both_off(browser):

    logger.info("Starting save settings OFF test")

    settings = SettingsPage(browser)

    settings.save_settings()

    message = settings.get_status_message()

    assert "Settings saved!" in message
    assert "TSA: OFF" in message
    assert "Rear Dome Light: OFF" in message

    logger.info("Both settings saved in OFF state")
    logger.info("Save settings OFF test PASSED")


# Test Cases 7-10: Data-driven testing
@pytest.mark.parametrize(
    "tsa_state, dome_state",
    [
        (True, True),
        (True, False),
        (False, True),
        (False, False)
    ]
)
def test_vehicle_settings_combinations(browser, tsa_state, dome_state):

    logger.info(
        f"Starting vehicle settings combination test: "
        f"TSA={tsa_state}, Dome Light={dome_state}"
    )

    settings = SettingsPage(browser)

    # Set the required states
    settings.set_tsa_state(tsa_state)
    settings.set_dome_light_state(dome_state)

    # Save settings
    settings.save_settings()

    # Get confirmation message
    message = settings.get_status_message()

    # Convert Boolean values into ON/OFF
    expected_tsa = "ON" if tsa_state else "OFF"
    expected_dome = "ON" if dome_state else "OFF"

    # Verify expected results
    assert "Settings saved!" in message
    assert f"TSA: {expected_tsa}" in message
    assert f"Rear Dome Light: {expected_dome}" in message

    logger.info(
        f"Vehicle settings combination test PASSED: "
        f"TSA={expected_tsa}, Dome Light={expected_dome}"
    )
