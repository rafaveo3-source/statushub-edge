from loguru import logger
import sys


def setup_logger():

    logger.remove()

    logger.add(
        sys.stdout,
        colorize=True,
        level="INFO",
        format="<green>{time:HH:mm:ss}</green> | <level>{message}</level>",
    )

    return logger