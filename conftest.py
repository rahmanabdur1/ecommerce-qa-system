# conftest.py — Jira Included

import pytest
import allure
import os
from src.config.config_manager import ConfigManager
from src.drivers.driver_factory import DriverFactory


@pytest.fixture(scope="session")
def config():
    return ConfigManager()


@pytest.fixture(scope="function")
def driver(request, config):
    drv = DriverFactory.create_driver(
        browser=config.get_browser(),
        headless=config.is_headless(),
        remote_url=(
            config.get_remote_url()
            if config.is_remote() else None)
    )
    DriverFactory.set_driver(drv)
    yield drv

    # ---- Failure Handling ----
    if hasattr(request.node, "rep_call") and \
       request.node.rep_call.failed:

        # 1. Screenshot capture
        try:
            screenshot = drv.get_screenshot_as_png()
            allure.attach(
                screenshot,
                name=f"FAILED_{request.node.name}",
                attachment_type=(
                    allure.attachment_type.PNG)
            )
            os.makedirs(
                "reports/screenshots",
                exist_ok=True)
            path = (
                f"reports/screenshots/"
                f"FAILED_{request.node.name}.png")
            with open(path, "wb") as f:
                f.write(screenshot)
        except Exception as e:
            print(f"Screenshot error: {e}")

        # 2. Jira Bug auto-create
        try:
            from src.utils.jira_helper import (
                JiraHelper)
            error_text = str(
                request.node.rep_call.longrepr
            )[:500]

            issue_key = JiraHelper.create_bug(
                summary=(
                    f"UI Test Failed: "
                    f"{request.node.name}"
                ),
                description=(
                    f"Test: {request.node.name}\n"
                    f"File: {request.node.fspath}\n"
                    f"Error: {error_text}"
                ),
                test_name=request.node.name
            )

            if issue_key:
                allure.attach(
                    f"Jira Issue: {issue_key}"
                    .encode(),
                    name="Jira Bug",
                    attachment_type=(
                        allure.attachment_type.TEXT)
                )
        except Exception as e:
            print(f"Jira error: {e}")

    DriverFactory.quit_driver()


@pytest.fixture(scope="session")
def api_client(config):
    from src.api.base_api import BaseApi
    return BaseApi(config.get_api_url())


@pytest.fixture(scope="session")
def auth_api_client(config):
    from src.api.base_api import BaseApi
    from src.utils.token_manager import (
        TokenManager)
    token = TokenManager.get_token()
    return BaseApi(
        config.get_api_url(), token=token)


@pytest.hookimpl(
    tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    setattr(item, f"rep_{rep.when}", rep)