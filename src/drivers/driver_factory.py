# src/drivers/driver_factory.py

import threading
from selenium import webdriver
from selenium.webdriver.chrome.options import (
    Options as ChromeOptions)
from selenium.webdriver.firefox.options import (
    Options as FirefoxOptions)
from selenium.webdriver.edge.options import (
    Options as EdgeOptions)
from selenium.webdriver.chrome.service import (
    Service as ChromeService)
from selenium.webdriver.firefox.service import (
    Service as FirefoxService)
from selenium.webdriver.edge.service import (
    Service as EdgeService)
from webdriver_manager.chrome import (
    ChromeDriverManager)
from webdriver_manager.firefox import (
    GeckoDriverManager)
from webdriver_manager.microsoft import (
    EdgeChromiumDriverManager)
from loguru import logger

_thread_local = threading.local()


class DriverFactory:

    @staticmethod
    def create_driver(browser="chrome",
                      headless=False,
                      remote_url=None):
        browser = browser.lower()
        logger.info(
            f"Creating driver: {browser} "
            f"| headless={headless} "
            f"| remote={remote_url is not None}"
        )

        if remote_url:
            return DriverFactory._create_remote(
                browser, headless, remote_url)
        elif browser == "chrome":
            return DriverFactory._create_chrome(
                headless)
        elif browser == "firefox":
            return DriverFactory._create_firefox(
                headless)
        elif browser == "edge":
            return DriverFactory._create_edge(
                headless)
        else:
            raise ValueError(
                f"Unsupported browser: {browser}")

    @staticmethod
    def _create_chrome(headless):
        options = ChromeOptions()
        if headless:
            options.add_argument("--headless")
            options.add_argument("--no-sandbox")
            options.add_argument(
                "--disable-dev-shm-usage")
        options.add_argument(
            "--window-size=1920,1080")
        options.add_argument(
            "--disable-extensions")
        options.add_argument("--disable-gpu")
        options.add_argument(
            "--disable-notifications")
        options.add_experimental_option(
            "excludeSwitches", ["enable-logging"])
        service = ChromeService(
            ChromeDriverManager().install())
        driver = webdriver.Chrome(
            service=service, options=options)
        driver.maximize_window()
        logger.info("✅ Chrome driver created")
        return driver

    @staticmethod
    def _create_firefox(headless):
        options = FirefoxOptions()
        if headless:
            options.add_argument("--headless")
        service = FirefoxService(
            GeckoDriverManager().install())
        driver = webdriver.Firefox(
            service=service, options=options)
        driver.maximize_window()
        logger.info("✅ Firefox driver created")
        return driver

    @staticmethod
    def _create_edge(headless):
        options = EdgeOptions()
        if headless:
            options.add_argument("--headless")
        service = EdgeService(
            EdgeChromiumDriverManager().install())
        driver = webdriver.Edge(
            service=service, options=options)
        driver.maximize_window()
        logger.info("✅ Edge driver created")
        return driver

    @staticmethod
    def _create_remote(browser,
                       headless, remote_url):
        options = ChromeOptions()
        if headless:
            options.add_argument("--headless")
        options.set_capability(
            "selenoid:options", {
                "enableVideo": True,
                "enableVNC":   True,
                "screenResolution": "1920x1080x24"
            })
        driver = webdriver.Remote(
            command_executor=remote_url,
            options=options
        )
        logger.info(
            f"✅ Remote driver: {remote_url}")
        return driver

    @staticmethod
    def set_driver(driver):
        _thread_local.driver = driver

    @staticmethod
    def get_driver():
        return getattr(
            _thread_local, "driver", None)

    @staticmethod
    def quit_driver():
        driver = DriverFactory.get_driver()
        if driver:
            try:
                driver.quit()
                logger.info("✅ Driver closed")
            except Exception as e:
                logger.error(
                    f"Driver quit error: {e}")
            finally:
                _thread_local.driver = None