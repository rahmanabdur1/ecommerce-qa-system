# tests/test_round1_verify.py

import pytest
from src.config.config_manager import ConfigManager
from src.drivers.driver_factory import DriverFactory
from src.utils.data_provider import (
    JsonDataProvider,
    FakerDataProvider)


def test_config_loads():
    config = ConfigManager()
    assert config.get_base_url() != ""
    assert config.get_api_url() != ""
    print(f"\nBase URL: {config.get_base_url()}")
    print(f"API URL:  {config.get_api_url()}")


def test_driver_creates_and_quits():
    driver = DriverFactory.create_driver(
        browser="chrome",
        headless=True
    )
    assert driver is not None
    driver.get("https://www.saucedemo.com")
    assert "Swag Labs" in driver.title
    print(f"\nTitle: {driver.title}")
    driver.quit()


def test_json_data_loads():
    users = JsonDataProvider.get_users()
    assert len(users) > 0
    assert "username" in users[0]
    print(f"\nUsers: {len(users)}")


def test_faker_generates_user():
    user = FakerDataProvider.user()
    assert "name"  in user
    assert "email" in user
    assert "@"     in user["email"]
    print(f"\nFake email: {user['email']}")


def test_api_reachable():
    import requests
    response = requests.get(
        "https://fakestoreapi.com/products/1")
    assert response.status_code == 200
    data = response.json()
    assert "title" in data
    print(f"\nProduct: {data['title']}")


def test_jira_helper_loads():
    from src.utils.jira_helper import JiraHelper
    # JIRA_BASE_URL not set → returns None
    # (no error thrown)
    result = JiraHelper.create_bug(
        summary="Test",
        description="Test",
        test_name="test_jira_helper_loads"
    )
    # None is fine — means Jira not configured
    # Configure .env to get real Jira bugs
    print(f"\nJira result: {result}")