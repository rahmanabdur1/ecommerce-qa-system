# src/utils/token_manager.py

import time
import requests
import os
from loguru import logger


class TokenManager:
    _cache = {}

    @classmethod
    def get_token(cls, role="user"):
        if role in cls._cache:
            if not cls._is_expired(role):
                logger.debug(
                    f"Cached token: {role}")
                return cls._cache[role]["token"]
        return cls._fetch_and_cache(role)

    @classmethod
    def _fetch_and_cache(cls, role):
        from src.config.config_manager import (
            ConfigManager)
        config = ConfigManager()
        credentials = cls._get_credentials(role)
        logger.info(
            f"Fetching token: {role}")
        try:
            response = requests.post(
                f"{config.get_api_url()}"
                f"/auth/login",
                json=credentials,
                timeout=10
            )
            if response.status_code == 200:
                token = response.json().get(
                    "token", "")
                cls._cache[role] = {
                    "token":      token,
                    "fetched_at": time.time()
                }
                logger.info(
                    f"✅ Token fetched: {role}")
                return token
            else:
                logger.warning(
                    f"Token failed: "
                    f"{response.status_code}")
                return ""
        except Exception as e:
            logger.error(f"Token error: {e}")
            return ""

    @classmethod
    def _is_expired(cls, role):
        age = (time.time() -
               cls._cache[role]["fetched_at"])
        return age > 3500

    @staticmethod
    def _get_credentials(role):
        return {
            "user": {
                "username": os.getenv(
                    "TEST_USERNAME", "mor_2314"),
                "password": os.getenv(
                    "TEST_PASSWORD", "83r5^_")
            },
            "admin": {
                "username": os.getenv(
                    "ADMIN_USERNAME", "mor_2314"),
                "password": os.getenv(
                    "ADMIN_PASSWORD", "83r5^_")
            }
        }.get(role, {
            "username": "mor_2314",
            "password": "83r5^_"
        })