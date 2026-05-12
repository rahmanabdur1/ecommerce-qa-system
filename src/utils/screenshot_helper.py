# src/utils/screenshot_helper.py

import os
import time
import allure
from loguru import logger


class ScreenshotHelper:

    DIR = "reports/screenshots"

    @classmethod
    def capture(cls, driver,
                name="screenshot"):
        os.makedirs(cls.DIR, exist_ok=True)
        timestamp = int(time.time())
        path = os.path.join(
            cls.DIR, f"{name}_{timestamp}.png")
        driver.save_screenshot(path)
        logger.info(f"Screenshot: {path}")
        return path

    @classmethod
    def capture_and_attach(cls, driver,
                           name="screenshot"):
        path = cls.capture(driver, name)
        with open(path, "rb") as f:
            allure.attach(
                f.read(),
                name=name,
                attachment_type=(
                    allure.attachment_type.PNG)
            )
        return path

    @classmethod
    def capture_baseline(cls, driver,
                         page_name):
        baseline_dir = "tests/visual/baseline"
        os.makedirs(baseline_dir, exist_ok=True)
        path = os.path.join(
            baseline_dir, f"{page_name}.png")
        driver.save_screenshot(path)
        logger.info(f"Baseline saved: {path}")
        return path