# src/utils/flake_tracker.py

import json
import os
from loguru import logger


class FlakeTracker:

    HISTORY_FILE = "logs/flake_history.json"

    @classmethod
    def record(cls, test_name, passed):
        history = cls._load()

        if test_name not in history:
            history[test_name] = []

        history[test_name].append(passed)
        history[test_name] = (
            history[test_name][-5:])
        cls._save(history)

        if cls._is_flaky(
                history[test_name]):
            logger.warning(
                f"⚠️ Flaky: {test_name}")
            from src.utils.notification_helper \
                import SlackNotifier
            SlackNotifier.send_flaky_alert(
                test_name)

    @staticmethod
    def _is_flaky(results):
        return (len(results) >= 3 and
                len(set(results)) > 1)

    @classmethod
    def _load(cls):
        if os.path.exists(cls.HISTORY_FILE):
            try:
                with open(cls.HISTORY_FILE) as f:
                    return json.load(f)
            except Exception:
                return {}
        return {}

    @classmethod
    def _save(cls, history):
        os.makedirs("logs", exist_ok=True)
        with open(cls.HISTORY_FILE, "w") as f:
            json.dump(history, f, indent=2)