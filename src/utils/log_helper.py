# src/utils/log_helper.py

import sys
import os
from loguru import logger


def setup_logging():
    logger.remove()

    # Console
    logger.add(
        sys.stdout,
        level="INFO",
        colorize=True,
        format=(
            "<green>{time:HH:mm:ss}</green> | "
            "<level>{level: <8}</level> | "
            "<cyan>{name}</cyan> | "
            "<white>{message}</white>"
        )
    )

    # File
    os.makedirs("logs", exist_ok=True)
    logger.add(
        "logs/{time:YYYY-MM-DD}.log",
        rotation="1 day",
        retention="30 days",
        level="DEBUG",
        format=(
            "{time:YYYY-MM-DD HH:mm:ss} | "
            "{level} | {name} | {message}"
        )
    )


setup_logging()