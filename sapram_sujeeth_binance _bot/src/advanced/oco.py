# oco.py
from logger_setup import get_logger
from validation import validate_symbol, validate_quantity, validate_price, validate_side
from utils import get_client

logger = get_logger('oco')

def place_oco(
    symbol,
    side,
    quantity,
    take_profit_price,
    stop_price,
    stop_limit_price=None,
    testnet=True
):
    """
    FUTURES OCO-like behavior:
    - Places a TAKE_PROFIT_MARKET order
    - Places a STOP_MARKET order
    - You must cancel the opposite order manually when one executes
    """

    symbol = symbol.upper()

    if not validate_symbol(symbol):
        raise ValueError("Invalid symbol")

    if not validate_side(side):
        raise ValueError("Invalid side")

    qty = validate_quantity(quantity)
    tp_price = validate_price(take_profit_price)
    sl_price = validate_price(stop_price)

    client = get_client(testnet=testnet)

    logger.info(
        "Placing OCO-like orders for %s | side=%s | qty=%s | TP=%s | SL=%s",
        symbol, side, qty, tp_price, sl_price
    )

    exit_side = 'SELL' if side.upper() == 'BUY' else 'BUY'

    try:
        # ✅ TAKE PROFIT MARKET
        tp = client.futures_create_order(
            symbol=symbol,
            side=exit_side,
            type='TAKE_PROFIT_MARKET',
            stopPrice=str(tp_price),
            quantity=float(qty)
        )

        # ✅ STOP LOSS MARKET
        sl = client.futures_create_order(
            symbol=symbol,
            side=exit_side,
            type='STOP_MARKET',
            stopPrice=str(sl_price),
            closePosition=False,
            quantity=float(qty)
        )

        logger.info("OCO TP Order: %s", tp)
        logger.info("OCO SL Order: %s", sl)

        return {
            'take_profit': tp,
            'stop_loss': sl
        }

    except Exception as e:
        logger.exception('OCO failed: %s', e)
        raise
