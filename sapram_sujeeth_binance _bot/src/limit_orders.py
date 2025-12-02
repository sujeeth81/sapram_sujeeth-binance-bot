# limit_orders.py
import argparse
from logger_setup import get_logger
from validation import validate_symbol, validate_side, validate_price, validate_quantity
from utils import get_client

logger = get_logger('limit_orders')

def place_limit_order(symbol: str, side: str, quantity: float, price: float, time_in_force='GTC', testnet: bool = True):
    
    if not validate_symbol(symbol):
        raise ValueError('Invalid symbol')
    
    if not validate_side(side):
        raise ValueError('Invalid side')
    
    q = validate_quantity(quantity)
    p = validate_price(price)

    client = get_client(testnet=testnet)

    logger.info('Placing LIMIT order %s %s @ %s', side, quantity, price)

    try:
        order = client.futures_create_order(
            symbol=symbol.upper(),
            side=side.upper(),
            type='LIMIT',
            timeInForce=time_in_force,
            quantity=float(q),
            price=str(p)
        )
        logger.info('Limit order response: %s', order)
        return order
    
    except Exception as e:
        logger.exception('Limit order failed: %s', e)
        raise


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('symbol')
    parser.add_argument('side')
    parser.add_argument('quantity')
    parser.add_argument('price')
    parser.add_argument('--testnet', action='store_true')
    
    args = parser.parse_args()
    
    place_limit_order(
        args.symbol,
        args.side,
        args.quantity,
        args.price,
        testnet=args.testnet
    )
