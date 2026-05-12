# src/utils/notification_helper.py

import os
from loguru import logger


class SlackNotifier:

    @staticmethod
    def send_message(message):
        token   = os.getenv("SLACK_TOKEN")
        channel = os.getenv(
            "SLACK_CHANNEL", "#qa-alerts")

        if not token:
            logger.warning(
                "SLACK_TOKEN not set, skip")
            return

        try:
            from slack_sdk import WebClient
            client = WebClient(token=token)
            client.chat_postMessage(
                channel=channel,
                text=message
            )
            logger.info(
                f"Slack → {channel}")
        except Exception as e:
            logger.error(f"Slack error: {e}")

    @classmethod
    def send_failure_alert(cls,
                           test_name, error):
        cls.send_message(
            f"🔴 Test FAILED: `{test_name}`\n"
            f"Error: {error}"
        )

    @classmethod
    def send_flaky_alert(cls, test_name):
        cls.send_message(
            f"⚠️ Flaky: `{test_name}`\n"
            f"Fix within 48hrs"
        )

    @classmethod
    def send_daily_summary(cls, passed,
                           failed, duration):
        emoji = "✅" if failed == 0 else "🔴"
        cls.send_message(
            f"{emoji} Daily QA Report\n"
            f"✅ Passed: {passed}\n"
            f"❌ Failed: {failed}\n"
            f"⏱️ Duration: {duration} min"
        )