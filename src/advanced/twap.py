import sys
import os
import time
from datetime import datetime, timedelta
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../..'))

from crypto_bot.bot import BasicBot
from crypto_bot.logger import get_logger

logger = get_logger()


def execute_twap(symbol, side, total_quantity, num_orders, interval_seconds, test=True):
    logger.info(f"TWAP: {side} {total_quantity} {symbol} in {num_orders} orders over {num_orders * interval_seconds}s")
    
    if total_quantity <= 0:
        raise ValueError("Total quantity must be positive")
    if num_orders <= 0:
        raise ValueError("Number of orders must be positive")
    if interval_seconds <= 0:
        raise ValueError("Interval must be positive")
    if side.upper() not in ('BUY', 'SELL'):
        raise ValueError("Side must be BUY or SELL")
    
    bot = BasicBot(testnet=True)
    order_size = total_quantity / num_orders
    logger.info(f"Order size: {order_size} per order")
    
    orders = []
    start_time = datetime.now()
    
    for i in range(num_orders):
        order_num = i + 1
        logger.info(f"Executing TWAP order {order_num}/{num_orders}")
        
        try:
            response = bot.place_order(
                symbol=symbol,
                side=side,
                order_type='MARKET',
                quantity=order_size,
                test=test
            )
            response['twap_order_num'] = order_num
            response['twap_total_orders'] = num_orders
            response['execution_time'] = datetime.now().isoformat()
            orders.append(response)
            logger.info(f"TWAP order {order_num}/{num_orders} done - ID: {response.get('orderId')}")
            
            if order_num < num_orders:
                logger.info(f"Waiting {interval_seconds}s...")
                time.sleep(interval_seconds)
        except Exception as e:
            logger.error(f"TWAP order {order_num}/{num_orders} failed: {e}")
            orders.append({
                'error': str(e),
                'twap_order_num': order_num,
                'twap_total_orders': num_orders
            })
    
    end_time = datetime.now()
    duration = (end_time - start_time).total_seconds()
    
    summary = {
        'strategy': 'TWAP',
        'symbol': symbol,
        'side': side,
        'total_quantity': total_quantity,
        'num_orders': num_orders,
        'order_size': order_size,
        'interval_seconds': interval_seconds,
        'start_time': start_time.isoformat(),
        'end_time': end_time.isoformat(),
        'duration_seconds': duration,
        'orders': orders,
        'successful_orders': len([o for o in orders if 'error' not in o]),
        'failed_orders': len([o for o in orders if 'error' in o])
    }
    
    logger.info(f"TWAP done - {summary['successful_orders']}/{num_orders} successful in {duration:.1f}s")
    return summary


if __name__ == '__main__':
    if len(sys.argv) < 6:
        print("Usage: python src/advanced/twap.py SYMBOL SIDE TOTAL_QTY NUM_ORDERS INTERVAL [--live]")
        print("Example: python src/advanced/twap.py BTCUSDT BUY 1.0 10 60")
        print("\nTWAP splits large order into smaller chunks over time")
        sys.exit(1)
    
    symbol = sys.argv[1].upper()
    side = sys.argv[2].upper()
    total_quantity = float(sys.argv[3])
    num_orders = int(sys.argv[4])
    interval_seconds = int(sys.argv[5])
    test_mode = '--live' not in sys.argv
    
    order_size = total_quantity / num_orders
    total_duration = num_orders * interval_seconds
    
    print(f"\n{'='*60}")
    print("TWAP STRATEGY (Time-Weighted Average Price)")
    print(f"{'='*60}")
    print(f"Symbol: {symbol}")
    print(f"Side: {side}")
    print(f"Total Quantity: {total_quantity}")
    print(f"Number of Orders: {num_orders}")
    print(f"Order Size: {order_size} per order")
    print(f"Interval: {interval_seconds} seconds")
    print(f"Total Duration: ~{total_duration} seconds")
    mode_text = 'DRY-RUN' if test_mode else 'LIVE'
    print(f"Mode: {mode_text}")
    print(f"{'='*60}\n")
    
    if not test_mode:
        confirm = input(f"Execute LIVE TWAP ({num_orders} orders)? (yes/no): ")
        if confirm.lower() != 'yes':
            print("Cancelled.")
            sys.exit(0)
    
    try:
        print("Starting TWAP execution...\n")
        result = execute_twap(symbol, side, total_quantity, num_orders, interval_seconds, test=test_mode)
        
        print(f"\n{'='*60}")
        print("TWAP STRATEGY COMPLETED")
        print(f"{'='*60}")
        print(f"Duration: {result['duration_seconds']:.1f} seconds")
        print(f"Successful: {result['successful_orders']}/{result['num_orders']}")
        print(f"Failed: {result['failed_orders']}/{result['num_orders']}")
        print("\nOrder Details:")
        for order in result['orders']:
            if 'error' in order:
                print(f"  Order {order['twap_order_num']}: FAILED - {order['error']}")
            else:
                print(f"  Order {order['twap_order_num']}: OK ID={order.get('orderId')}")
    except Exception as e:
        print(f"\nFAILED: {e}")
        sys.exit(1)
