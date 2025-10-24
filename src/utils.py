from loguru import logger

logger.add("bot.log", rotation="1 MB", level="INFO", format="{time} {level} {message}")

def validate_symbol(symbol: str):
    if not symbol.endswith("USDT"):
        raise ValueError("Only USDT pairs supported")
    return symbol

def validate_side(side: str):
    if side not in ["BUY", "SELL"]:
        raise ValueError("Invalid order side")
    return side

def validate_qty(qty: float):
    if qty <= 0:
        raise ValueError("Quantity must be positive")
    return qty
