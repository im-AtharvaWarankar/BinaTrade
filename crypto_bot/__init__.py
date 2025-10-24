# __init__.py
# Makes crypto_bot a Python package

from .bot import BasicBot
from .logger import get_logger

__all__ = ['BasicBot', 'get_logger']
