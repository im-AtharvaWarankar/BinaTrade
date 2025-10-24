import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../..'))

from binance.exceptions import BinanceAPIException
from crypto_bot.bot import BasicBot
from crypto_bot.logger import get_logger

logger = get_logger()


def place_stop_limit_order(symbol, side, quantity, stop_price, limit_price, test=True):
    logger.info(f"Stop-Limit: {side} {quantity} {symbol} Stop@{stop_price} Limit@{limit_price}")
    bot = BasicBot(testnet=True)
    
    if stop_price <= 0 or limit_price <= 0:
        raise ValueError("Prices must be positive")
    if quantity <= 0:
        raise ValueError("Quantity must be positive")
    if side.upper() not in ('BUY', 'SELL'):
        raise ValueError("Side must be BUY or SELL")
    
    if test:
        logger.info("Test mode: Simulating stop-limit order")
        simulated = {
            'orderId': int(os.urandom(4).hex(), 16),
            'status': 'NEW',
            'symbol': symbol.upper(),
            'side': side.upper(),
            'type': 'STOP',
            'origQty': quantity,
            'stopPrice': stop_price,
            'price': limit_price,
            'timeInForce': 'GTC'
        }
        logger.info(f"Stop-Limit simulated. ID: {simulated['orderId']}")
        return simulated
    
    try:
        response = bot.client.futures_create_order(
            symbol=symbol.upper(),
            side=side.upper(),
            type='STOP',
            quantity=quantity,
            price=limit_price,
            stopPrice=stop_price,
            timeInForce='GTC'
        )
        logger.info(f"Stop-Limit placed - ID: {response.get('orderId')}")
        return response
    except BinanceAPIException as e:
        logger.error(f"Stop-Limit failed: {e}")
        raise


if __name__ == '__main__':
    if len(sys.argv) < 6:
        print("Usage: python src/advanced/stop_limit.py SYMBOL SIDE QTY STOP_PRICE LIMIT_PRICE [--live]")
        print("Example: python src/advanced/stop_limit.py BTCUSDT BUY 0.01 49000 49500")
        print("\nWhen market price hits STOP_PRICE, limit order placed at LIMIT_PRICE")
        sys.exit(1)
    
    symbol = sys.argv[1].upper()
    side = sys.argv[2].upper()
    quantity = float(sys.argv[3])
    stop_price = float(sys.argv[4])
    limit_price = float(sys.argv[5])
    test_mode = '--live' not in sys.argv
    
    print(f"\n{'='*60}")
    print("STOP-LIMIT ORDER")
    print(f"{'='*60}")
    print(f"Symbol: {symbol}")
    print(f"Side: {side}")
    print(f"Quantity: {quantity}")
    print(f"Stop Price: {stop_price}")
    print(f"Limit Price: {limit_price}")
    mode_str = 'DRY-RUN' if test_mode else 'LIVE'
    print(f"Mode: {mode_str}")
    print(f"{'='*60}\n")
    
    if not test_mode:
        confirm = input("Execute LIVE stop-limit? (yes/no): ")
        if confirm.lower() != 'yes':
            print("Cancelled.")
            sys.exit(0)
    
    try:
        result = place_stop_limit_order(symbol, side, quantity, stop_price, limit_price, test=test_mode)
        print("\nSUCCESS!")
        print(f"Order ID: {result.get('orderId')}")
        print(f"Status: {result.get('status')}")
        print(f"Symbol: {result.get('symbol')}")
        print(f"Side: {result.get('side')}")
        print(f"Type: {result.get('type')}")
        print(f"Quantity: {result.get('origQty')}")
        print(f"Stop Price: {result.get('stopPrice')}")
        print(f"Limit Price: {result.get('price')}")
    except Exception as e:
        print(f"\nFAILED: {e}")
        sys.exit(1)
