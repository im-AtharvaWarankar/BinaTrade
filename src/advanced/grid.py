import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../..'))

from crypto_bot.bot import BasicBot
from crypto_bot.logger import get_logger

logger = get_logger()


def create_grid_strategy(symbol, lower_price, upper_price, num_grids, quantity_per_grid, test=True):
    logger.info(f"Grid: {symbol} range {lower_price}-{upper_price} with {num_grids} grids, {quantity_per_grid} per grid")
    
    if lower_price <= 0 or upper_price <= 0:
        raise ValueError("Prices must be positive")
    if lower_price >= upper_price:
        raise ValueError("Lower price must be less than upper price")
    if num_grids < 2:
        raise ValueError("Number of grids must be at least 2")
    if quantity_per_grid <= 0:
        raise ValueError("Quantity per grid must be positive")
    
    bot = BasicBot(testnet=True)
    
    price_range = upper_price - lower_price
    grid_spacing = price_range / (num_grids - 1)
    grid_levels = [lower_price + (i * grid_spacing) for i in range(num_grids)]
    
    logger.info(f"Grid spacing: {grid_spacing}")
    logger.info(f"Grid levels: {grid_levels}")
    
    middle_price = (lower_price + upper_price) / 2
    buy_orders = []
    sell_orders = []
    
    print(f"\n{'='*60}")
    print("Placing Grid Orders...")
    print(f"{'='*60}\n")
    
    for i, price in enumerate(grid_levels):
        grid_num = i + 1
        
        try:
            if price < middle_price:
                logger.info(f"Placing BUY at grid {grid_num}: {price}")
                response = bot.place_order(
                    symbol=symbol,
                    side='BUY',
                    order_type='LIMIT',
                    quantity=quantity_per_grid,
                    price=price,
                    test=test
                )
                response['grid_level'] = grid_num
                response['grid_price'] = price
                buy_orders.append(response)
                print(f"BUY Grid {grid_num}: Price={price}, Qty={quantity_per_grid}, ID={response.get('orderId')}")
            elif price > middle_price:
                logger.info(f"Placing SELL at grid {grid_num}: {price}")
                response = bot.place_order(
                    symbol=symbol,
                    side='SELL',
                    order_type='LIMIT',
                    quantity=quantity_per_grid,
                    price=price,
                    test=test
                )
                response['grid_level'] = grid_num
                response['grid_price'] = price
                sell_orders.append(response)
                print(f"SELL Grid {grid_num}: Price={price}, Qty={quantity_per_grid}, ID={response.get('orderId')}")
        except Exception as e:
            logger.error(f"Failed grid order at level {grid_num}: {e}")
            print(f"Grid {grid_num} FAILED: {e}")
    
    summary = {
        'strategy': 'GRID',
        'symbol': symbol,
        'lower_price': lower_price,
        'upper_price': upper_price,
        'middle_price': middle_price,
        'num_grids': num_grids,
        'grid_spacing': grid_spacing,
        'quantity_per_grid': quantity_per_grid,
        'grid_levels': grid_levels,
        'buy_orders': buy_orders,
        'sell_orders': sell_orders,
        'total_buy_orders': len(buy_orders),
        'total_sell_orders': len(sell_orders),
        'total_orders': len(buy_orders) + len(sell_orders)
    }
    
    logger.info(f"Grid done - {len(buy_orders)} buy, {len(sell_orders)} sell orders")
    return summary


if __name__ == '__main__':
    if len(sys.argv) < 6:
        print("Usage: python src/advanced/grid.py SYMBOL LOWER UPPER NUM_GRIDS QTY_PER_GRID [--live]")
        print("Example: python src/advanced/grid.py BTCUSDT 45000 55000 10 0.01")
        print("\nGrid places multiple buy/sell orders across price range")
        sys.exit(1)
    
    symbol = sys.argv[1].upper()
    lower_price = float(sys.argv[2])
    upper_price = float(sys.argv[3])
    num_grids = int(sys.argv[4])
    quantity_per_grid = float(sys.argv[5])
    test_mode = '--live' not in sys.argv
    
    price_range = upper_price - lower_price
    grid_spacing = price_range / (num_grids - 1)
    total_quantity = quantity_per_grid * num_grids
    
    print(f"\n{'='*60}")
    print("GRID TRADING STRATEGY")
    print(f"{'='*60}")
    print(f"Symbol: {symbol}")
    print(f"Price Range: {lower_price} - {upper_price}")
    print(f"Range Size: {price_range}")
    print(f"Number of Grids: {num_grids}")
    print(f"Grid Spacing: {grid_spacing}")
    print(f"Quantity per Grid: {quantity_per_grid}")
    print(f"Total Quantity: ~{total_quantity}")
    mode_str = 'DRY-RUN' if test_mode else 'LIVE'
    print(f"Mode: {mode_str}")
    print(f"{'='*60}\n")
    
    if not test_mode:
        confirm = input(f"Execute LIVE grid ({num_grids} orders)? (yes/no): ")
        if confirm.lower() != 'yes':
            print("Cancelled.")
            sys.exit(0)
    
    try:
        result = create_grid_strategy(symbol, lower_price, upper_price, num_grids, quantity_per_grid, test=test_mode)
        
        print(f"\n{'='*60}")
        print("GRID STRATEGY SETUP COMPLETE")
        print(f"{'='*60}")
        print(f"Total Orders: {result['total_orders']}")
        print(f"  - Buy Orders: {result['total_buy_orders']}")
        print(f"  - Sell Orders: {result['total_sell_orders']}")
        print("\nGrid Config:")
        print(f"  Lower: {result['lower_price']}")
        print(f"  Middle: {result['middle_price']}")
        print(f"  Upper: {result['upper_price']}")
        print(f"  Spacing: {result['grid_spacing']}")
    except Exception as e:
        print(f"\nFAILED: {e}")
        sys.exit(1)
