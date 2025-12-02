# logger_setup.py
import logging
from logging.handlers import RotatingFileHandler
import os

LOG_FILE = os.getenv('BOT_LOG', 'bot.log')

def get_logger(name=__name__):
    logger = logging.getLogger(name)

    # Prevent adding handlers multiple times
    if logger.handlers:
        return logger

    logger.setLevel(logging.INFO)

    # File handler
    handler = RotatingFileHandler(LOG_FILE, maxBytes=5_000_000, backupCount=3)
    fmt = logging.Formatter('%(asctime)s | %(levelname)s | %(name)s | %(message)s')
    handler.setFormatter(fmt)
    logger.addHandler(handler)

    # Console handler
    console = logging.StreamHandler()
    console.setFormatter(fmt)
    logger.addHandler(console)

    return logger
