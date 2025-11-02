"""
Utility functions for Selenium tests
"""
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.common.exceptions import TimeoutException, NoSuchElementException
import time


def wait_for_element(driver, by, value, timeout=10):
    """
    Wait for an element to be present
    
    Args:
        driver: WebDriver instance
        by: Locator strategy (By.ID, By.XPATH, etc.)
        value: Locator value
        timeout: Maximum wait time in seconds
    
    Returns:
        WebElement if found, None otherwise
    """
    try:
        element = WebDriverWait(driver, timeout).until(
            EC.presence_of_element_located((by, value))
        )
        return element
    except TimeoutException:
        print(f"Element not found: {by}={value}")
        return None


def wait_for_clickable(driver, by, value, timeout=10):
    """
    Wait for an element to be clickable
    
    Args:
        driver: WebDriver instance
        by: Locator strategy
        value: Locator value
        timeout: Maximum wait time in seconds
    
    Returns:
        WebElement if clickable, None otherwise
    """
    try:
        element = WebDriverWait(driver, timeout).until(
            EC.element_to_be_clickable((by, value))
        )
        return element
    except TimeoutException:
        print(f"Element not clickable: {by}={value}")
        return None


def safe_click(driver, element):
    """
    Safely click an element with retry logic
    
    Args:
        driver: WebDriver instance
        element: WebElement to click
    
    Returns:
        True if successful, False otherwise
    """
    try:
        element.click()
        return True
    except Exception as e:
        print(f"Click failed, trying JavaScript click: {e}")
        try:
            driver.execute_script("arguments[0].click();", element)
            return True
        except Exception as e2:
            print(f"JavaScript click also failed: {e2}")
            return False


def scroll_to_element(driver, element):
    """
    Scroll to make element visible
    
    Args:
        driver: WebDriver instance
        element: WebElement to scroll to
    """
    driver.execute_script("arguments[0].scrollIntoView(true);", element)
    time.sleep(0.5)  # Brief pause for smooth scrolling


def take_screenshot(driver, filepath):
    """
    Take screenshot and save to file
    
    Args:
        driver: WebDriver instance
        filepath: Path to save screenshot
    
    Returns:
        True if successful, False otherwise
    """
    try:
        driver.save_screenshot(filepath)
        print(f"📸 Screenshot saved: {filepath}")
        return True
    except Exception as e:
        print(f"Failed to take screenshot: {e}")
        return False


def highlight_element(driver, element, duration=1):
    """
    Highlight an element temporarily (useful for debugging/recording)
    
    Args:
        driver: WebDriver instance
        element: WebElement to highlight
        duration: How long to highlight (seconds)
    """
    original_style = element.get_attribute('style')
    driver.execute_script(
        "arguments[0].setAttribute('style', arguments[1]);",
        element,
        "border: 3px solid red; background-color: yellow;"
    )
    time.sleep(duration)
    driver.execute_script(
        "arguments[0].setAttribute('style', arguments[1]);",
        element,
        original_style
    )


def wait_for_page_load(driver, timeout=30):
    """
    Wait for page to fully load
    
    Args:
        driver: WebDriver instance
        timeout: Maximum wait time
    """
    WebDriverWait(driver, timeout).until(
        lambda d: d.execute_script('return document.readyState') == 'complete'
    )


def get_element_text_safely(element):
    """
    Safely get text from element
    
    Args:
        element: WebElement
    
    Returns:
        Element text or empty string
    """
    try:
        return element.text.strip()
    except Exception:
        return ""


def is_element_present(driver, by, value):
    """
    Check if element is present without waiting
    
    Args:
        driver: WebDriver instance
        by: Locator strategy
        value: Locator value
    
    Returns:
        True if present, False otherwise
    """
    try:
        driver.find_element(by, value)
        return True
    except NoSuchElementException:
        return False


def select_dropdown_by_value(driver, select_element, value):
    """
    Select dropdown option by value
    
    Args:
        driver: WebDriver instance
        select_element: Select WebElement
        value: Value to select
    """
    from selenium.webdriver.support.ui import Select
    select = Select(select_element)
    select.select_by_value(value)


def clear_and_send_keys(element, text):
    """
    Clear input field and enter new text
    
    Args:
        element: Input WebElement
        text: Text to enter
    """
    element.clear()
    time.sleep(0.2)
    element.send_keys(text)
