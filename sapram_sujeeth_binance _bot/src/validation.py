# validation.py
from decimal import Decimal, InvalidOperation

SUPPORTED_SIDE = {'BUY', 'SELL'}

def validate_symbol(symbol: str) -> bool:
    # Basic check: uppercase alphanumeric and usually ends with USDT
    if not symbol or not isinstance(symbol, str):
        return False

    symbol = symbol.upper()
    return symbol.endswith('USDT') and symbol.isalnum()

def validate_side(side: str) -> bool:
    return side.upper() in SUPPORTED_SIDE

def validate_quantity(qty) -> Decimal:
    try:
        d = Decimal(str(qty))
    except (InvalidOperation, TypeError):
        raise ValueError('Quantity must be numeric')

    if d <= 0:
        raise ValueError('Quantity must be > 0')

    return d

def validate_price(price) -> Decimal:
    try:
        d = Decimal(str(price))
    except (InvalidOperation, TypeError):
        raise ValueError('Price must be numeric')

    if d <= 0:
        raise ValueError('Price must be > 0')

    return d
