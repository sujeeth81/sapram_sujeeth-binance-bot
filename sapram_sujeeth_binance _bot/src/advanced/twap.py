# twap.py
import time
from logger_setup import get_logger
from validation import validate_symbol, validate_quantity, validate_side
from utils import get_client


logger = get_logger('twap')


def execute_twap(
    symbol,
    side,
    total_quantity,
    num_slices=10,
    interval_seconds=60,
    testnet=True
):
    symbol = symbol.upper()

    if not validate_symbol(symbol):
        raise ValueError("Invalid symbol")

    if not validate_side(side):
        raise ValueError("Invalid side")

    q = validate_quantity(total_quantity)
    slice_qty = float(q) / num_slices

    client = get_client(testnet=testnet)

    logger.info(
        'Executing TWAP %s %s total=%s slices=%d',
        side, symbol, q, num_slices
    )

    results = []

    for i in range(num_slices):
        try:
            logger.info(
                'TWAP slice %d/%d: qty=%s',
                i + 1, num_slices, slice_qty
            )

            r = client.futures_create_order(
                symbol=symbol,
                side=side.upper(),
                type='MARKET',
                quantity=slice_qty
            )

            results.append(r)

        except Exception as e:
            logger.exception('TWAP slice failed: %s', e)
            raise

        time.sleep(interval_seconds)

    return results
