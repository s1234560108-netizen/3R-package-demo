"""Example module for the demo package"""

from .logger_config import logger


def hello_world(message):
    """Example function to say Hello world with a message"""
    logger.debug("This is DEBUG level log message")
    logger.info("This is INFO level log message")
    logger.warning("This is WARN level log message")
    logger.error("This is ERROR level log message")
    return f"Hello world!: {message}"


def calculate_yield(passed: int, total: int) -> float:
    """Calculate the percentage of products that pass inspection."""
    if not isinstance(passed, int) or not isinstance(total, int):
        raise ValueError("Product counts must be integers.")

    if total <= 0:
        raise ValueError("Total must be greater than zero.")

    if passed < 0 or passed > total:
        raise ValueError("Passed must be between zero and total.")

    return passed / total * 100
