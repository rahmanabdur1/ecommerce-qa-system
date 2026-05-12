# src/utils/data_provider.py

import json
import os
from loguru import logger


class JsonDataProvider:

    @staticmethod
    def load(filename):
        env = os.getenv("TEST_ENV", "dev")
        path = f"testdata/{env}/{filename}"
        try:
            with open(path,
                      encoding="utf-8") as f:
                data = json.load(f)
                logger.debug(f"Loaded: {path}")
                return data
        except FileNotFoundError:
            logger.error(
                f"Not found: {path}")
            return {}

    @staticmethod
    def get_users():
        return JsonDataProvider.load(
            "users.json").get("users", [])

    @staticmethod
    def get_user(index=0):
        users = JsonDataProvider.get_users()
        return users[index] if users else {}

    @staticmethod
    def get_products():
        return JsonDataProvider.load(
            "products.json").get("products", [])


class ExcelDataProvider:

    @staticmethod
    def load(filename, sheet="Sheet1"):
        from openpyxl import load_workbook
        path = f"testdata/{filename}"
        try:
            wb = load_workbook(path)
            ws = wb[sheet]
            headers = [c.value for c in ws[1]]
            return [
                dict(zip(headers,
                         [c.value for c in row]))
                for row in ws.iter_rows(
                    min_row=2)
                if any(c.value for c in row)
            ]
        except FileNotFoundError:
            logger.error(
                f"Excel not found: {path}")
            return []


class FakerDataProvider:

    @staticmethod
    def user():
        from faker import Faker
        fake = Faker()
        return {
            "name":     fake.name(),
            "email":    fake.email(),
            "password": fake.password(
                length=10),
            "phone":    fake.phone_number(),
            "address":  fake.address()
        }

    @staticmethod
    def product():
        from faker import Faker
        fake = Faker()
        return {
            "title":       (fake.word()
                            .capitalize()),
            "price":       round(
                fake.pyfloat(
                    min_value=1,
                    max_value=500), 2),
            "description": fake.sentence(),
            "category":    "electronics",
            "image":       "https://i.pravatar.cc"
        }

    @staticmethod
    def order():
        from faker import Faker
        fake = Faker()
        return {
            "userId": fake.random_int(1, 10),
            "date":   "2024-01-01",
            "products": [{
                "productId": fake.random_int(
                    1, 20),
                "quantity":  fake.random_int(
                    1, 5)
            }]
        }