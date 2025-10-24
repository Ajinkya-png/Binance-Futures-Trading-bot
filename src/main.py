import argparse
import sys
import os

# Add the parent directory to Python path to fix import issues
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.market_orders import place_market_order
from src.limit_orders import place_limit_order
from src.advanced.oco import place_oco_order
from src.advanced.twap import execute_twap_order

def main():
    parser = argparse.ArgumentParser(description="Binance Futures Trading Bot")
    parser.add_argument("order_type", choices=["market", "limit", "oco", "twap"], help="Type of order")
    parser.add_argument("symbol", help="Trading pair (e.g., BTCUSDT)")
    parser.add_argument("side", choices=["BUY", "SELL"], help="Order side")
    parser.add_argument("quantity", type=float, help="Order quantity")
    parser.add_argument("--price", type=float, help="Limit price (for limit orders) or take-profit price (for OCO)")
    parser.add_argument("--stop-price", type=float, help="Stop price (for OCO orders)")
    parser.add_argument("--stop-limit-price", type=float, help="Stop limit price (for OCO orders)")
    parser.add_argument("--intervals", type=int, default=3, help="Number of intervals (for TWAP, default: 3)")
    parser.add_argument("--delay", type=int, default=10, help="Delay between orders in seconds (for TWAP, default: 10)")

    args = parser.parse_args()

    try:
        if args.order_type == "market":
            result = place_market_order(args.symbol, args.side, args.quantity)
        elif args.order_type == "limit":
            if args.price is None:
                print("Error: --price required for limit orders")
                return
            result = place_limit_order(args.symbol, args.side, args.quantity, args.price)
        elif args.order_type == "oco":
            if None in [args.price, args.stop_price, args.stop_limit_price]:
                print("Error: OCO requires --price, --stop-price, and --stop-limit-price")
                return
            result = place_oco_order(args.symbol, args.quantity, args.price, args.stop_price, args.stop_limit_price)
        elif args.order_type == "twap":
            result = execute_twap_order(args.symbol, args.side, args.quantity, args.intervals, args.delay)
        
        if result:
            print("Order executed successfully!")
        else:
            print("Order failed. Check bot.log for details.")
                
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()