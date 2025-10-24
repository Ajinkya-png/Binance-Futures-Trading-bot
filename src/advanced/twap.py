import time
from datetime import datetime
from src.config import client
from src.utils import logger, validate_symbol, validate_side, validate_qty


def execute_twap_order(symbol, side, total_quantity, intervals, delay_seconds):
    """
    Execute a TWAP (Time Weighted Average Price) order.

    Args:
        symbol (str): Trading pair (e.g., BTCUSDT)
        side (str): BUY or SELL
        total_quantity (float): Total quantity to trade
        intervals (int): Number of sub-orders to execute
        delay_seconds (int): Delay (in seconds) between each order
    """
    try:
        symbol = validate_symbol(symbol)
        side = validate_side(side)
        total_quantity = validate_qty(total_quantity)

        # Validate intervals and delay
        if intervals <= 0:
            raise ValueError("Intervals must be greater than 0")
        if delay_seconds <= 0:
            raise ValueError("Delay must be greater than 0")

        # Divide total quantity into equal parts with proper precision
        sub_quantity = total_quantity / intervals
        
        # Apply symbol-specific precision
        if symbol == "BTCUSDT":
            sub_quantity = round(sub_quantity, 3)  # BTC: 3 decimal places
        elif symbol == "ETHUSDT":
            sub_quantity = round(sub_quantity, 2)  # ETH: 2 decimal places
        elif symbol == "ADAUSDT":
            sub_quantity = round(sub_quantity, 0)  # ADA: whole numbers
        else:
            sub_quantity = round(sub_quantity, 3)  # Default: 3 decimal places

        # Check if sub-quantity meets minimum requirements
        if sub_quantity <= 0:
            raise ValueError("Sub-quantity too small after division")

        logger.info(f"Starting TWAP: {intervals} orders of {sub_quantity} {symbol}, every {delay_seconds}s")
        print(f"Starting TWAP: {intervals} orders of {sub_quantity} {symbol}")

        results = []
        for i in range(intervals):
            try:
                order = client.futures_create_order(
                    symbol=symbol,
                    side=side,
                    type="MARKET",
                    quantity=sub_quantity
                )
                status_msg = f"TWAP order {i+1}/{intervals}: {order['orderId']}"
                logger.info(f"[{datetime.now()}] {status_msg}")
                print(f"{status_msg}")
                results.append(order)
            except Exception as e:
                error_msg = f"Error placing TWAP sub-order {i+1}: {e}"
                logger.error(error_msg)
                print(f"{error_msg}")

            if i < intervals - 1:
                print(f"Waiting {delay_seconds} seconds...")
                time.sleep(delay_seconds)  # wait before next order

        logger.info(f"TWAP Completed for {symbol}. Total Orders: {len(results)}")
        print(f"TWAP Completed! {len(results)}/{intervals} orders successful")
        return results

    except Exception as e:
        error_msg = f"TWAP Execution Failed: {e}"
        logger.error(error_msg)
        print(f"{error_msg}")
        return None