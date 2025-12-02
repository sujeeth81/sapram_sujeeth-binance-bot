# grid_strategy.py
from logger_setup import get_logger
from validation import validate_symbol, validate_price, validate_quantity
from utils import get_client

logger = get_logger('grid')

def run_grid(symbol, lower_price, upper_price, grid_size, total_quantity, testnet=True):
    """
    Divide price range into grid_size levels and place alternating buy/sell limit orders
    """

    symbol = symbol.upper()
    if not validate_symbol(symbol):
        raise ValueError('Invalid trading symbol')

    p_low = validate_price(lower_price)
    p_high = validate_price(upper_price)
    q = validate_quantity(total_quantity)

    if p_low >= p_high:
        raise ValueError('lower_price must be < upper_price')

    if grid_size <= 0:
        raise ValueError('grid_size must be > 0')

    step = (p_high - p_low) / grid_size
    client = get_client(testnet=testnet)
    orders = []

    logger.info(
        "Starting GRID strategy: %s | low=%s high=%s grids=%s total_qty=%s",
        symbol, p_low, p_high, grid_size, q
    )

    for i in range(grid_size + 1):
        price = float(p_low + step * i)
        qty = float(q) / (grid_size + 1)

        try:
            buy = client.futures_create_order(
                symbol=symbol,
                side='BUY',
                type='LIMIT',
                quantity=qty,
                price=str(price),
                timeInForce='GTC'
            )

            sell = client.futures_create_order(
                symbol=symbol,
                side='SELL',
                type='LIMIT',
                quantity=qty,
                price=str(price + 0.5)
            )

            orders.append((buy, sell))
            logger.info("Grid level %d placed: BUY @ %s, SELL @ %s", i + 1, price, price + 0.5)

        except Exception as e:
            logger.exception('Grid order failed: %s', e)
            raise

    return orders
