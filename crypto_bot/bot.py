import time
from typing import Optional, Dict, Any

from binance.client import Client
from binance.exceptions import BinanceAPIException, BinanceRequestException

from .config import (
    API_KEY,
    API_SECRET,
    TESTNET_FUTURES_BASE_URL,
    MAX_RETRIES,
    RETRY_BACKOFF,)
from .logger import get_logger
logger = get_logger()
class BasicBot:
    def __init__(
        self,
        api_key: str = API_KEY,
        api_secret: str = API_SECRET,
        testnet: bool = True,):
        self.testnet = testnet
        self.client = Client(api_key, api_secret)
        if testnet:
            self.client.API_URL = TESTNET_FUTURES_BASE_URL
        logger.info('Initialized BasicBot (testnet=%s)', testnet)

    def validate_input(
        self,
        symbol: str,
        side: str,
        order_type: str,
        quantity: float,
        price: Optional[float] = None,) -> None:
        side = side.upper()
        order_type = order_type.upper()

        if not symbol or not isinstance(symbol, str):
            raise ValueError('Invalid symbol')
        if side not in ('BUY', 'SELL'):
            raise ValueError('Invalid side; must be BUY or SELL')
        if order_type not in ('MARKET', 'LIMIT'):
            raise ValueError('Invalid order type; must be MARKET or LIMIT')
        if quantity <= 0:
            raise ValueError('Quantity must be positive')
        if order_type == 'LIMIT' and (price is None or price <= 0):
            raise ValueError('LIMIT orders require a positive price')

    def _request_with_retries(self, func, *args, **kwargs) -> Dict[str, Any]:
        retries = 0
        backoff = 1.0
        while True:
            try:
                logger.debug(
                    'API Request: %s, args=%s, kwargs=%s',
                    getattr(func, '__name__', str(func)),
                    args,
                    kwargs,
                )
                resp = func(*args, **kwargs)
                logger.debug('API Response: %s', resp)
                return resp
            except (BinanceRequestException, BinanceAPIException) as e:
                logger.error('API error: %s', e)
                if retries >= MAX_RETRIES:
                    logger.error('Max retries reached')
                    raise
                retries += 1
                time.sleep(backoff)
                backoff *= RETRY_BACKOFF

    def place_order(
        self,
        symbol: str,
        side: str,
        order_type: str,
        quantity: float,
        price: Optional[float] = None,
        reduce_only: bool = False,
        time_in_force: str = 'GTC',
        test: bool = False,) -> Dict[str, Any]:
        symbol = symbol.upper()
        side = side.upper()
        order_type = order_type.upper()

        self.validate_input(symbol, side, order_type, quantity, price)

        order_params = {
            'symbol': symbol,
            'side': side,
            'type': order_type,
            'quantity': quantity,
        }
        if order_type == 'LIMIT':
            order_params.update({'price': price, 'timeInForce': time_in_force})

        logger.info(
            'Placing %s order - %s, %s @ %s',
            side,
            symbol,
            quantity,
            order_type,
        )
        logger.debug('Order params: %s', order_params)

        if test:
            logger.info(
                'Test mode enabled: simulating order (no on-chain action)'
            )
            simulated = {
                'orderId': int(time.time()),
                'status': 'NEW',
                'symbol': symbol,
                'side': side,
                'type': order_type,
                'origQty': quantity,
                'price': price or 0,
            }
            logger.info(
                'SIMULATION SUCCESS: Order simulated. ID: %s',
                simulated['orderId'],
            )
            return simulated

        try:
            resp = self._request_with_retries(
                self.client.futures_create_order,
                **order_params,
            )
            logger.info('Order placed. ID: %s', resp.get('orderId'))
            return resp
        except Exception as e:
            logger.error('Failed to place order: %s', e)
            raise
