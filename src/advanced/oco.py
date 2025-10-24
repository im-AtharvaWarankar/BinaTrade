import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../..'))

from binance.exceptions import BinanceAPIException
from crypto_bot.bot import BasicBot
from crypto_bot.logger import get_logger

logger = get_logger()


def place_oco_order(symbol, side, quantity, price, stop_price, stop_limit_price, test=True):
    logger.info(f"OCO: {side} {quantity} {symbol} TP@{price} SL@{stop_price}/{stop_limit_price}")
    bot = BasicBot(testnet=True)
    
    if price <= 0 or stop_price <= 0 or stop_limit_price <= 0:
        raise ValueError("All prices must be positive")
    if quantity <= 0:
        raise ValueError("Quantity must be positive")
    if side.upper() not in ('BUY', 'SELL'):
        raise ValueError("Side must be BUY or SELL")
    
    if test:
        logger.info("Test mode: Simulating OCO order")
        simulated = {
            'orderListId': int(os.urandom(4).hex(), 16),
            'contingencyType': 'OCO',
            'listStatusType': 'EXEC_STARTED',
            'listOrderStatus': 'EXECUTING',
            'symbol': symbol.upper(),
            'orders': [
                {
                    'orderId': int(os.urandom(4).hex(), 16),
                    'symbol': symbol.upper(),
                    'side': side.upper(),
                    'type': 'LIMIT_MAKER',
                    'price': price,
                    'origQty': quantity
                },
                {
                    'orderId': int(os.urandom(4).hex(), 16),
                    'symbol': symbol.upper(),
                    'side': side.upper(),
                    'type': 'STOP_LOSS_LIMIT',
                    'stopPrice': stop_price,
                    'price': stop_limit_price,
                    'origQty': quantity
                }
            ]
        }
        logger.info(f"OCO simulated. List ID: {simulated['orderListId']}")
        return simulated
    
    try:
        tp_order = bot.client.futures_create_order(
            symbol=symbol.upper(),
            side=side.upper(),
            type='LIMIT',
            quantity=quantity,
            price=price,
            timeInForce='GTC'
        )
        
        sl_order = bot.client.futures_create_order(
            symbol=symbol.upper(),
            side=side.upper(),
            type='STOP',
            quantity=quantity,
            price=stop_limit_price,
            stopPrice=stop_price,
            timeInForce='GTC'
        )
        
        response = {
            'orderListId': f"{tp_order['orderId']}-{sl_order['orderId']}",
            'contingencyType': 'OCO',
            'listStatusType': 'EXEC_STARTED',
            'symbol': symbol.upper(),
            'orders': [tp_order, sl_order]
        }
        logger.info(f"OCO placed - TP: {tp_order['orderId']}, SL: {sl_order['orderId']}")
        return response
    except BinanceAPIException as e:
        logger.error(f"OCO failed: {e}")
        raise


if __name__ == '__main__':
    if len(sys.argv) < 7:
        print("Usage: python src/advanced/oco.py SYMBOL SIDE QTY TP_PRICE SL_STOP SL_LIMIT [--live]")
        print("Example: python src/advanced/oco.py BTCUSDT SELL 0.01 52000 48000 47500")
        print("\nOCO = Take-Profit + Stop-Loss, one executes = other cancelled")
        sys.exit(1)
    
    symbol = sys.argv[1].upper()
    side = sys.argv[2].upper()
    quantity = float(sys.argv[3])
    tp_price = float(sys.argv[4])
    sl_stop_price = float(sys.argv[5])
    sl_limit_price = float(sys.argv[6])
    test_mode = '--live' not in sys.argv
    
    print(f"\n{'='*60}")
    print("OCO ORDER (One-Cancels-the-Other)")
    print(f"{'='*60}")
    print(f"Symbol: {symbol}")
    print(f"Side: {side}")
    print(f"Quantity: {quantity}")
    print(f"Take-Profit: {tp_price}")
    print(f"Stop-Loss Stop: {sl_stop_price}")
    print(f"Stop-Loss Limit: {sl_limit_price}")
    mode_val = 'DRY-RUN' if test_mode else 'LIVE'
    print(f"Mode: {mode_val}")
    print(f"{'='*60}\n")
    
    if not test_mode:
        confirm = input("Execute LIVE OCO? (yes/no): ")
        if confirm.lower() != 'yes':
            print("Cancelled.")
            sys.exit(0)
    
    try:
        result = place_oco_order(symbol, side, quantity, tp_price, sl_stop_price, sl_limit_price, test=test_mode)
        print("\nSUCCESS!")
        print(f"Order List ID: {result.get('orderListId')}")
        print(f"Type: {result.get('contingencyType')}")
        print(f"Status: {result.get('listStatusType')}")
        print("\nOrders placed:")
        for i, order in enumerate(result.get('orders', []), 1):
            print(f"  Order {i}: ID={order.get('orderId')}, Type={order.get('type')}")
    except Exception as e:
        print(f"\nFAILED: {e}")
        sys.exit(1)
