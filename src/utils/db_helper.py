# src/utils/db_helper.py

import os
from sqlalchemy import create_engine, text
from loguru import logger

class DbHelper:
    def __init__(self):
        db_url = os.getenv("DB_URL")
        self.engine = create_engine(db_url)
        logger.info("DB connection established")

    def execute_query(self, query, params=None):
        with self.engine.connect() as conn:
            result = conn.execute(
                text(query), params or {})
            return result.fetchall()

    def verify_record_exists(self, table, condition):
        query = f"SELECT 1 FROM {table} WHERE {condition}"
        result = self.execute_query(query)
        return len(result) > 0

    def verify_record_count(self, table, condition):
        query = (f"SELECT COUNT(*) FROM {table} "
                 f"WHERE {condition}")
        result = self.execute_query(query)
        return result[0][0]

    def cleanup(self, table, condition):
        logger.info(f"Cleaning: DELETE FROM {table} "
                    f"WHERE {condition}")
        with self.engine.connect() as conn:
            conn.execute(
                text(f"DELETE FROM {table} "
                     f"WHERE {condition}"))
            conn.commit()