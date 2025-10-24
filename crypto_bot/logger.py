# logger.py
# Sets up a rotating file logger and console handler

import logging
import logging.handlers
from pathlib import Path
from .config import LOG_FILE

LOG_PATH = Path(LOG_FILE)
LOG_PATH.parent.mkdir(parents=True, exist_ok=True)

logger = logging.getLogger('crypto_bot')
logger.setLevel(logging.DEBUG)

# File handler
file_handler = logging.handlers.RotatingFileHandler(
    LOG_PATH,
    maxBytes=5 * 1024 * 1024,
    backupCount=2,
    encoding='utf-8',
)
file_formatter = logging.Formatter(
    '[%(asctime)s] %(levelname)s: %(message)s', '%Y-%m-%d %H:%M:%S'
)
file_handler.setFormatter(file_formatter)
file_handler.setLevel(logging.DEBUG)

# Console handler
console_handler = logging.StreamHandler()
console_formatter = logging.Formatter('%(levelname)s: %(message)s')
console_handler.setFormatter(console_formatter)
console_handler.setLevel(logging.INFO)

# Avoid adding multiple handlers in case of repeated imports
if not logger.handlers:
    logger.addHandler(file_handler)
    logger.addHandler(console_handler)

# Exported helper

    
def get_logger():
    """Return configured logger instance for the bot.

    Keeps a module-level logger to avoid duplicate handlers on repeated
    imports.
    """
    return logger
