import argparse
import sys
from decimal import Decimal

from .bot import BasicBot
from .logger import get_logger

logger = get_logger()


def parse_args():
    parser = argparse.ArgumentParser(
        description='Simple Binance Futures Testnet CLI Bot'
    )
    parser.add_argument(
        '--dry-run',
        action='store_true',
        help='Enable dry-run mode (no real orders)',
    )
    return parser.parse_args()


def prompt_order():
    symbol = input('Symbol (default BTCUSDT): ').strip() or 'BTCUSDT'
    side = input('Side (BUY/SELL): ').strip().upper()
    order_type = input('Order Type (MARKET/LIMIT): ').strip().upper()
    qty_raw = input('Quantity: ').strip()
    price_raw = None
    if order_type == 'LIMIT':
        price_raw = input('Price: ').strip()

    try:
        quantity = float(Decimal(qty_raw))
    except Exception:
        print('Invalid quantity')
        return None

    price = None
    if price_raw:
        try:
            price = float(Decimal(price_raw))
        except Exception:
            print('Invalid price')
            return None

    return {
        'symbol': symbol,
        'side': side,
        'order_type': order_type,
        'quantity': quantity,
        'price': price,
    }


def main():
    args = parse_args()
    bot = BasicBot()

    print('Welcome to the simple Binance Futures Testnet CLI Bot')
    print('Dry-run mode:', args.dry_run)

    while True:
        data = prompt_order()
        if data is None:
            continue
        confirm = input('Place order? (y/N): ').strip().lower()
        if confirm != 'y':
            print('Cancelled')
            continue
        try:
            resp = bot.place_order(
                symbol=data['symbol'],
                side=data['side'],
                order_type=data['order_type'],
                quantity=data['quantity'],
                price=data['price'],
                test=args.dry_run,
            )
            print('Order response:', resp)
        except Exception as e:
            logger.error('Order failed: %s', e)
            print('Order failed:', e)

        again = input('Place another order? (y/N): ').strip().lower()
        if again != 'y':
            break


if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print('\nExiting...')
        sys.exit(0)
