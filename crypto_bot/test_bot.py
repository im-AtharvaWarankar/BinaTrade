from crypto_bot.bot import BasicBot
from crypto_bot.logger import get_logger

logger = get_logger()
def test_market_order():
    print("Testing market order...")
    bot = BasicBot(testnet=True)
    
    try:
        response = bot.place_order(
            symbol='BTCUSDT',
            side='BUY',
            order_type='MARKET',
            quantity=0.001,
            test=True  # Dry-run mode
        )
        print("PASS: Market order test passed")
        print(f"  Order ID: {response.get('orderId')}")
        print(f"  Status: {response.get('status')}")
        return True
    except Exception as e:
        print(f"FAIL: Market order test failed: {e}")
        return False


def test_limit_order():
    print("\nTesting limit order...")
    bot = BasicBot(testnet=True)
    
    try:
        response = bot.place_order(
            symbol='ETHUSDT',
            side='SELL',
            order_type='LIMIT',
            quantity=0.01,
            price=2000.0,
            test=True  # Dry-run mode
        )
        print("PASS: Limit order test passed")
        print(f"  Order ID: {response.get('orderId')}")
        print(f"  Status: {response.get('status')}")
        print(f"  Price: {response.get('price')}")
        return True
    except Exception as e:
        print(f"FAIL: Limit order test failed: {e}")
        return False


def test_validation():
    print("\nTesting input validation...")
    bot = BasicBot(testnet=True)
    
    tests_passed = 0
    
    try:
        bot.validate_input('BTCUSDT', 'INVALID', 'MARKET', 0.001)
        print("FAIL: Invalid side validation failed")
    except ValueError:
        print("PASS: Invalid side caught correctly")
        tests_passed += 1
    
    try:
        bot.validate_input('BTCUSDT', 'BUY', 'MARKET', -0.001)
        print("FAIL: Invalid quantity validation failed")
    except ValueError:
        print("PASS: Invalid quantity caught correctly")
        tests_passed += 1
    
    try:
        bot.validate_input('BTCUSDT', 'BUY', 'LIMIT', 0.001, None)
        print("FAIL: Missing price validation failed")
    except ValueError:
        print("PASS: Missing price caught correctly")
        tests_passed += 1
    
    return tests_passed == 3


if __name__ == '__main__':
    print("=" * 60)
    print("Crypto Trading Bot - Test Suite (Dry-Run Mode)")
    print("=" * 60)
    
    results = []
    results.append(test_market_order())
    results.append(test_limit_order())
    results.append(test_validation())
    
    print("\n" + "=" * 60)
    print(f"Test Results: {sum(results)}/{len(results)} passed")
    print("=" * 60)
    
    if all(results):
        print("\nAll tests passed! Bot is ready to use.")
        print("\nNext steps:")
        print("1. Set your Binance Testnet API keys in config.py or env vars")
        print("2. Run: python -m crypto_bot.cli --dry-run")
        print("3. Remove --dry-run flag to place real testnet orders")
    else:
        print("\nSome tests failed. Please review the output above.")

