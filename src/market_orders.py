from src.config import client
from src.utils import logger, validate_symbol, validate_side, validate_qty


def place_market_order(symbol, side, quantity):
    try:
        symbol = validate_symbol(symbol)
        side = validate_side(side)
        qty = validate_qty(quantity)

        order = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="MARKET",
            quantity=qty
        )
        logger.info(f"Market Order: {order}")
        return order
    except Exception as e:
        logger.error(f"Error placing market order: {e}")
        return None
