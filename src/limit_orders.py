import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from crypto_bot.bot import BasicBot
from crypto_bot.logger import get_logger

logger = get_logger()


def place_limit_order(symbol, side, quantity, price, test=True):
    logger.info(f"Limit Order: {side} {quantity} {symbol} @ {price}")
    bot = BasicBot(testnet=True)
    
    try:
        response = bot.place_order(
            symbol=symbol,
            side=side,
            order_type='LIMIT',
            quantity=quantity,
            price=price,
            test=test
        )
        logger.info(f"Limit order success - ID: {response.get('orderId')}")
        return response
    except Exception as e:
        logger.error(f"Limit order failed: {e}")
        raise


if __name__ == '__main__':
    if len(sys.argv) < 5:
        print("Usage: python src/limit_orders.py SYMBOL SIDE QTY PRICE [--live]")
        print("Example: python src/limit_orders.py BTCUSDT BUY 0.01 50000")
        sys.exit(1)
    
    symbol = sys.argv[1].upper()
    side = sys.argv[2].upper()
    quantity = float(sys.argv[3])
    price = float(sys.argv[4])
    test_mode = '--live' not in sys.argv
    
    print(f"\n{'='*60}")
    print("LIMIT ORDER")
    print(f"{'='*60}")
    print(f"Symbol: {symbol}")
    print(f"Side: {side}")
    print(f"Quantity: {quantity}")
    print(f"Price: {price}")
    mode_txt = 'DRY-RUN (Simulation)' if test_mode else 'LIVE'
    print(f"Mode: {mode_txt}")
    print(f"{'='*60}\n")
    
    if not test_mode:
        confirm = input("Execute LIVE order? (yes/no): ")
        if confirm.lower() != 'yes':
            print("Cancelled.")
            sys.exit(0)
    
    try:
        result = place_limit_order(symbol, side, quantity, price, test=test_mode)
        print("\nSUCCESS!")
        print(f"Order ID: {result.get('orderId')}")
        print(f"Status: {result.get('status')}")
        print(f"Symbol: {result.get('symbol')}")
        print(f"Side: {result.get('side')}")
        print(f"Quantity: {result.get('origQty')}")
        print(f"Limit Price: {result.get('price')}")
    except Exception as e:
        print(f"\nFAILED: {e}")
        sys.exit(1)
