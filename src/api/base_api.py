# src/api/base_api.py

import time
import requests
from loguru import logger


class BaseApi:
    def __init__(self, base_url, token=None):
        self.base_url = base_url
        self.session = requests.Session()
        self.session.headers.update({
            "Content-Type": "application/json",
            "Accept":       "application/json"
        })
        if token:
            self.session.headers.update({
                "Authorization": f"Bearer {token}"
            })
        logger.info(
            f"API Client ready: {base_url}")

    def get(self, endpoint, params=None):
        url = f"{self.base_url}{endpoint}"
        logger.info(f"GET → {url}")
        start = time.time()
        response = self.session.get(
            url, params=params)
        ms = (time.time() - start) * 1000
        logger.info(
            f"← {response.status_code} "
            f"| {ms:.0f}ms")
        return response

    def post(self, endpoint, body=None):
        url = f"{self.base_url}{endpoint}"
        logger.info(f"POST → {url} | {body}")
        start = time.time()
        response = self.session.post(
            url, json=body)
        ms = (time.time() - start) * 1000
        logger.info(
            f"← {response.status_code} "
            f"| {ms:.0f}ms")
        return response

    def put(self, endpoint, body=None):
        url = f"{self.base_url}{endpoint}"
        logger.info(f"PUT → {url}")
        response = self.session.put(
            url, json=body)
        logger.info(
            f"← {response.status_code}")
        return response

    def delete(self, endpoint):
        url = f"{self.base_url}{endpoint}"
        logger.info(f"DELETE → {url}")
        response = self.session.delete(url)
        logger.info(
            f"← {response.status_code}")
        return response

    def patch(self, endpoint, body=None):
        url = f"{self.base_url}{endpoint}"
        logger.info(f"PATCH → {url}")
        response = self.session.patch(
            url, json=body)
        logger.info(
            f"← {response.status_code}")
        return response