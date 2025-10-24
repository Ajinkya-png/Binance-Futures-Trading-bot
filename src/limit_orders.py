from src.config import client
from src.utils import logger, validate_symbol, validate_side, validate_qty


def place_limit_order(symbol, side, quantity, price):
    try:
        symbol = validate_symbol(symbol)
        side = validate_side(side)
        qty = validate_qty(quantity)

        order = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="LIMIT",
            timeInForce="GTC",
            quantity=qty,
            price=str(price)
        )
        logger.info(f"Limit Order: {order}")
        return order
    except Exception as e:
        logger.error(f"Error placing limit order: {e}")
        return None
