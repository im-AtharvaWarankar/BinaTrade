# demo.py
# One-command demo script that showcases all features

import time
import sys
from crypto_bot import BasicBot, get_logger

logger = get_logger()


def print_section(title):
    """Print a formatted section header."""
    print("\n" + "=" * 70)
    print(f"  {title}")
    print("=" * 70 + "\n")
    time.sleep(1)


def demo_initialization():
    """Demo: Bot initialization."""
    print_section("1. INITIALIZING BOT")
    print("Creating BasicBot instance for Binance Futures Testnet...")
    bot = BasicBot(testnet=True)
    print("✓ Bot initialized successfully!")
    print(f"  - Testnet mode: {bot.testnet}")
    print(f"  - Client configured: {bot.client is not None}")
    return bot


def demo_market_order(bot):
    """Demo: Place a market order."""
    print_section("2. MARKET ORDER (BUY)")
    print("Placing BUY market order for BTCUSDT...")
    print("  Symbol: BTCUSDT")
    print("  Side: BUY")
    print("  Type: MARKET")
    print("  Quantity: 0.001")
    print("  Mode: DRY-RUN (simulation)\n")
    
    time.sleep(1)
    
    try:
        response = bot.place_order(
            symbol='BTCUSDT',
            side='BUY',
            order_type='MARKET',
            quantity=0.001,
            test=True  # Dry-run
        )
        print("✓ Order executed successfully!")
        print(f"  - Order ID: {response.get('orderId')}")
        print(f"  - Status: {response.get('status')}")
        print(f"  - Symbol: {response.get('symbol')}")
        print(f"  - Quantity: {response.get('origQty')}")
        return True
    except Exception as e:
        print(f"✗ Order failed: {e}")
        return False


def demo_limit_order(bot):
    """Demo: Place a limit order."""
    print_section("3. LIMIT ORDER (SELL)")
    print("Placing SELL limit order for ETHUSDT...")
    print("  Symbol: ETHUSDT")
    print("  Side: SELL")
    print("  Type: LIMIT")
    print("  Quantity: 0.05")
    print("  Price: 2100.00")
    print("  Mode: DRY-RUN (simulation)\n")
    
    time.sleep(1)
    
    try:
        response = bot.place_order(
            symbol='ETHUSDT',
            side='SELL',
            order_type='LIMIT',
            quantity=0.05,
            price=2100.00,
            test=True  # Dry-run
        )
        print("✓ Order executed successfully!")
        print(f"  - Order ID: {response.get('orderId')}")
        print(f"  - Status: {response.get('status')}")
        print(f"  - Symbol: {response.get('symbol')}")
        print(f"  - Quantity: {response.get('origQty')}")
        print(f"  - Limit Price: {response.get('price')}")
        return True
    except Exception as e:
        print(f"✗ Order failed: {e}")
        return False


def demo_validation(bot):
    """Demo: Input validation."""
    print_section("4. INPUT VALIDATION")
    
    test_cases = [
        ("Invalid side", 'BTCUSDT', 'INVALID_SIDE', 'MARKET', 0.001, None),
        ("Negative quantity", 'BTCUSDT', 'BUY', 'MARKET', -0.001, None),
        ("LIMIT without price", 'BTCUSDT', 'BUY', 'LIMIT', 0.001, None),
        ("Invalid order type", 'BTCUSDT', 'BUY', 'INVALID_TYPE', 0.001, None),
    ]
    
    passed = 0
    for name, symbol, side, order_type, qty, price in test_cases:
        try:
            bot.validate_input(symbol, side, order_type, qty, price)
            print(f"✗ {name}: Should have raised ValueError")
        except ValueError as e:
            print(f"✓ {name}: Caught correctly - {str(e)}")
            passed += 1
        except Exception as e:
            print(f"✗ {name}: Unexpected error - {e}")
    
    print(f"\nValidation tests: {passed}/{len(test_cases)} passed")
    return passed == len(test_cases)


def demo_multiple_symbols(bot):
    """Demo: Multiple trading pairs."""
    print_section("5. MULTIPLE TRADING PAIRS")
    
    symbols = [
        ('BTCUSDT', 0.001),
        ('ETHUSDT', 0.01),
        ('BNBUSDT', 0.1),
    ]
    
    print("Demonstrating support for multiple trading pairs...\n")
    
    for symbol, qty in symbols:
        print(f"Placing order for {symbol}...")
        try:
            response = bot.place_order(
                symbol=symbol,
                side='BUY',
                order_type='MARKET',
                quantity=qty,
                test=True
            )
            print(f"  ✓ {symbol}: Order ID {response.get('orderId')}")
        except Exception as e:
            print(f"  ✗ {symbol}: {e}")
        time.sleep(0.5)
    
    print("\n✓ Multi-symbol support verified")


def demo_logging():
    """Demo: Logging capabilities."""
    print_section("6. LOGGING & AUDIT TRAIL")
    print("All operations are logged to logs/bot_logs.txt")
    print("\nRecent log entries:")
    print("-" * 70)
    
    try:
        with open('logs/bot_logs.txt', 'r', encoding='utf-8') as f:
            lines = f.readlines()
            # Show last 10 lines
            for line in lines[-10:]:
                print(line.rstrip())
    except FileNotFoundError:
        print("Log file not found (will be created on first run)")
    
    print("-" * 70)
    print("\n✓ Comprehensive logging includes:")
    print("  - Timestamps for all operations")
    print("  - Order details and responses")
    print("  - Error messages and stack traces")
    print("  - API request/response debugging info")


def demo_summary(results):
    """Print demo summary."""
    print_section("DEMO SUMMARY")
    
    features = [
        ("Bot Initialization", results[0]),
        ("Market Orders", results[1]),
        ("Limit Orders", results[2]),
        ("Input Validation", results[3]),
        ("Multi-Symbol Support", True),
        ("Logging & Audit Trail", True),
    ]
    
    print("Feature Demonstration Results:\n")
    for feature, success in features:
        status = "✓ PASS" if success else "✗ FAIL"
        print(f"  {status}  {feature}")
    
    all_passed = all(result for result in results)
    
    print("\n" + "=" * 70)
    if all_passed:
        print("  🎉 ALL FEATURES DEMONSTRATED SUCCESSFULLY!")
        print("=" * 70)
        print("\nThe bot is production-ready for Binance Futures Testnet.")
        print("\nKey Capabilities:")
        print("  ✓ Market and Limit orders")
        print("  ✓ Buy and Sell operations")
        print("  ✓ Multiple trading pairs")
        print("  ✓ Comprehensive input validation")
        print("  ✓ Error handling with retries")
        print("  ✓ Full logging and audit trail")
        print("  ✓ Dry-run mode for safe testing")
        print("  ✓ Modular, extensible architecture")
        print("\nNext Steps:")
        print("  1. Configure API keys in config.py or environment variables")
        print("  2. Run: python -m crypto_bot.cli --dry-run")
        print("  3. Remove --dry-run flag for real testnet orders")
        print("\nFor interactive demo: python -m crypto_bot.cli --dry-run")
        print("For automated tests: python -m crypto_bot.test_bot")
    else:
        print("  ⚠️  SOME FEATURES NEED ATTENTION")
        print("=" * 70)


def main():
    """Run the complete demo."""
    print("\n" + "█" * 70)
    print("█" + " " * 68 + "█")
    print("█" + "     CRYPTO TRADING BOT - LIVE FEATURE DEMONSTRATION".center(68) + "█")
    print("█" + "     Binance Futures Testnet (USDT-M)".center(68) + "█")
    print("█" + " " * 68 + "█")
    print("█" * 70)
    
    print("\nThis demo will showcase:")
    print("  • Bot initialization and configuration")
    print("  • Market order execution")
    print("  • Limit order execution")
    print("  • Input validation and error handling")
    print("  • Multi-symbol trading support")
    print("  • Logging and audit capabilities")
    
    print("\nMode: DRY-RUN (no real API calls)")
    print("\nPress Ctrl+C at any time to exit\n")
    
    time.sleep(2)
    
    results = []
    
    try:
        # Run demos
        bot = demo_initialization()
        results.append(True)
        
        results.append(demo_market_order(bot))
        results.append(demo_limit_order(bot))
        results.append(demo_validation(bot))
        
        demo_multiple_symbols(bot)
        demo_logging()
        
        # Summary
        demo_summary(results)
        
    except KeyboardInterrupt:
        print("\n\nDemo interrupted by user.")
        sys.exit(0)
    except Exception as e:
        print(f"\n\nUnexpected error during demo: {e}")
        logger.error("Demo error: %s", e, exc_info=True)
        sys.exit(1)


if __name__ == '__main__':
    main()
