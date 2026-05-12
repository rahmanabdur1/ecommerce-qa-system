

import configparser
import os
from dotenv import load_dotenv

load_dotenv()


class ConfigManager:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._load()
        return cls._instance

    def _load(self):
        env = os.getenv("TEST_ENV", "dev")
        self.config = configparser.ConfigParser()
        config_path = os.path.join(
            os.path.dirname(__file__),
            f"{env}.ini"
        )
        self.config.read(config_path)
        print(f"✅ Config loaded: {env}")

    def get_base_url(self):
        return self.config["DEFAULT"]["base_url"]

    def get_api_url(self):
        return self.config["DEFAULT"]["api_base_url"]

    def get_browser(self):
        return self.config["DEFAULT"]["browser"]

    def is_headless(self):
        return self.config["DEFAULT"].getboolean(
            "headless")

    def get_timeout(self):
        return self.config["DEFAULT"].getint(
            "timeout")

    def is_remote(self):
        return self.config["DEFAULT"].getboolean(
            "remote", fallback=False)

    def get_remote_url(self):
        return os.getenv(
            "REMOTE_URL",
            "http://localhost:4444/wd/hub"
        )

    def get_db_url(self):
        return os.getenv("DB_URL")