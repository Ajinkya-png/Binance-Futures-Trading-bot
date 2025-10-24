from src.config import client
from src.utils import logger, validate_symbol, validate_qty


def place_oco_order(symbol, quantity, price, stop_price, stop_limit_price):
    """
    Place OCO-style orders for Binance Futures (using separate orders since Futures doesn't support native OCO)
    """
    try:
        symbol = validate_symbol(symbol)
        quantity = validate_qty(quantity)
        
        # Validate price relationships
        if price <= stop_price:
            error_msg = f"Price ({price}) must be greater than stop-price ({stop_price}) for OCO SELL orders"
            logger.error(error_msg)
            print(f" {error_msg}")
            return None

        logger.info(f"Placing OCO-style orders for {symbol}: TP@{price}, SL@{stop_price}")

        # Place Take Profit Limit Order
        take_profit_order = client.futures_create_order(
            symbol=symbol,
            side="SELL",
            type="LIMIT",
            timeInForce="GTC",
            quantity=quantity,
            price=str(price),
            reduceOnly=True  # Important for futures to reduce position
        )
        
        # Place Stop Market Order for stop loss
        stop_loss_order = client.futures_create_order(
            symbol=symbol,
            side="SELL",
            type="STOP_MARKET",
            quantity=quantity,
            stopPrice=str(stop_price),
            reduceOnly=True
        )
        
        logger.info(f" OCO-style orders placed - TP: {take_profit_order['orderId']}, SL: {stop_loss_order['orderId']}")
        print(f"OCO-style orders placed successfully!")
        print(f"   Take Profit Limit: {take_profit_order['orderId']} @ {price}")
        print(f"   Stop Loss Market: {stop_loss_order['orderId']} @ {stop_price}")
        
        return {
            "take_profit": take_profit_order,
            "stop_loss": stop_loss_order
        }
        
    except Exception as e:
        logger.error(f"Error placing OCO-style orders: {e}")
        print(f"Error placing OCO-style orders: {e}")
        return None