

import requests
import os
import base64
from loguru import logger


class JiraHelper:

    @classmethod
    def _get_headers(cls):
        email     = os.getenv("JIRA_EMAIL")
        api_token = os.getenv("JIRA_API_TOKEN")

        if not email or not api_token:
            logger.warning(
                "JIRA credentials not set")
            return {}

        credentials = base64.b64encode(
            f"{email}:{api_token}".encode()
        ).decode()

        return {
            "Authorization": (
                f"Basic {credentials}"),
            "Content-Type":  "application/json"
        }

    @classmethod
    def create_bug(cls, summary,
                   description, test_name):
        base_url    = os.getenv("JIRA_BASE_URL")
        project_key = os.getenv(
            "JIRA_PROJECT_KEY", "QA")

        if not base_url:
            logger.warning(
                "JIRA_BASE_URL not set, skip")
            return None

        url = f"{base_url}/rest/api/3/issue"
        payload = {
            "fields": {
                "project": {
                    "key": project_key},
                "summary": (
                    f"[AUTO] {summary}"),
                "description": {
                    "type":    "doc",
                    "version": 1,
                    "content": [{
                        "type": "paragraph",
                        "content": [{
                            "type": "text",
                            "text": description
                        }]
                    }]
                },
                "issuetype": {"name": "Bug"},
                "labels": [
                    "automation",
                    "auto-created"],
                "priority": {"name": "High"}
            }
        }
        try:
            response = requests.post(
                url,
                json=payload,
                headers=cls._get_headers(),
                timeout=10
            )
            if response.status_code == 201:
                issue_key = (
                    response.json()["key"])
                logger.info(
                    f"✅ Jira Bug: "
                    f"{issue_key} ← {test_name}")
                return issue_key
            else:
                logger.error(
                    f"Jira failed: "
                    f"{response.status_code}")
                return None
        except Exception as e:
            logger.error(f"Jira error: {e}")
            return None

    @classmethod
    def add_comment(cls, issue_key, comment):
        base_url = os.getenv("JIRA_BASE_URL")
        if not base_url:
            return
        url = (f"{base_url}/rest/api/3/issue"
               f"/{issue_key}/comment")
        payload = {
            "body": {
                "type":    "doc",
                "version": 1,
                "content": [{
                    "type": "paragraph",
                    "content": [{
                        "type": "text",
                        "text": comment
                    }]
                }]
            }
        }
        try:
            requests.post(
                url,
                json=payload,
                headers=cls._get_headers(),
                timeout=10
            )
            logger.info(
                f"Comment added: {issue_key}")
        except Exception as e:
            logger.error(
                f"Comment error: {e}")

    @classmethod
    def get_issue(cls, issue_key):
        base_url = os.getenv("JIRA_BASE_URL")
        if not base_url:
            return None
        url = (f"{base_url}/rest/api/3/issue"
               f"/{issue_key}")
        try:
            return requests.get(
                url,
                headers=cls._get_headers(),
                timeout=10
            ).json()
        except Exception as e:
            logger.error(
                f"Get issue error: {e}")
            return None