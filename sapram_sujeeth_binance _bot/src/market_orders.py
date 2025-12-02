# market_orders.py
import argparse
from logger_setup import get_logger
from validation import validate_symbol, validate_side, validate_quantity
from utils import get_client

logger = get_logger('market_orders')

def place_market_order(symbol: str, side: str, quantity: float, testnet: bool = True):
    
    symbol = symbol.upper()

    if not validate_symbol(symbol):
        logger.error('Invalid symbol: %s', symbol)
        raise ValueError('Invalid symbol')

    if not validate_side(side):
        logger.error('Invalid side: %s', side)
        raise ValueError('Invalid side')

    q = validate_quantity(quantity)

    client = get_client(testnet=testnet)

    logger.info('Placing MARKET order: %s %s %s', side, symbol, q)

    try:
        order = client.futures_create_order(
            symbol=symbol,
            side=side.upper(),
            type='MARKET',
            quantity=float(q)
        )
        logger.info('Order placed: %s', order)
        return order

    except Exception as e:
        logger.exception('Failed to place market order: %s', e)
        raise


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('symbol')
    parser.add_argument('side')
    parser.add_argument('quantity')
    parser.add_argument('--testnet', action='store_true')

    args = parser.parse_args()

    place_market_order(
        args.symbol,
        args.side,
        args.quantity,
        testnet=args.testnet
    )
