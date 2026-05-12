# src/pages/base_page.py

from selenium.webdriver.support.ui import (
    WebDriverWait)
from selenium.webdriver.support import (
    expected_conditions as EC)
from selenium.common.exceptions import (
    TimeoutException,
    NoSuchElementException)
from loguru import logger


class BasePage:
    def __init__(self, driver, timeout=30):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def click(self, locator):
        logger.debug(f"Click: {locator}")
        try:
            element = self.wait.until(
                EC.element_to_be_clickable(locator))
            element.click()
        except TimeoutException:
            logger.error(
                f"Not clickable: {locator}")
            raise

    def enter_text(self, locator, text):
        logger.debug(
            f"Enter '{text}': {locator}")
        try:
            element = self.wait.until(
                EC.visibility_of_element_located(
                    locator))
            element.clear()
            element.send_keys(text)
        except TimeoutException:
            logger.error(
                f"Not found: {locator}")
            raise

    def get_text(self, locator):
        try:
            return self.wait.until(
                EC.visibility_of_element_located(
                    locator)).text
        except TimeoutException:
            logger.error(
                f"Cannot get text: {locator}")
            return ""

    def is_displayed(self, locator):
        try:
            return self.wait.until(
                EC.visibility_of_element_located(
                    locator)).is_displayed()
        except TimeoutException:
            return False

    def is_element_present(self, locator):
        try:
            self.driver.find_element(*locator)
            return True
        except NoSuchElementException:
            return False

    def get_current_url(self):
        return self.driver.current_url

    def get_title(self):
        return self.driver.title

    def navigate_to(self, url):
        logger.info(f"Navigate: {url}")
        self.driver.get(url)

    def scroll_to_element(self, locator):
        element = self.wait.until(
            EC.presence_of_element_located(locator))
        self.driver.execute_script(
            "arguments[0].scrollIntoView(true);",
            element)

    def wait_for_url_contains(self,
                               text, timeout=10):
        try:
            WebDriverWait(
                self.driver, timeout).until(
                EC.url_contains(text))
            return True
        except TimeoutException:
            return False

    def get_all_elements_text(self, locator):
        elements = self.driver.find_elements(
            *locator)
        return [el.text for el in elements]