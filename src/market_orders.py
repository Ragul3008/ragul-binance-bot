"""market_orders.py
CLI to place a market order:
  python src/market_orders.py BTCUSDT BUY 0.001
"""
import sys, logging
from client import get_client
from decimal import Decimal, InvalidOperation

logging.basicConfig(filename='../bot.log', level=logging.INFO,
                    format='%(asctime)s %(levelname)s: %(message)s')

def validate_side(side):
    s = side.upper()
    if s not in ('BUY','SELL'):
        raise ValueError('side must be BUY or SELL')
    return s

def validate_symbol(sym):
    if not sym or not sym.isalnum():
        raise ValueError('symbol looks invalid')
    return sym.upper()

def validate_qty(q):
    try:
        qd = Decimal(q)
    except InvalidOperation:
        raise ValueError('quantity must be numeric')
    if qd <= 0:
        raise ValueError('quantity must be > 0')
    return float(qd)

def place_market_order(symbol, side, qty):
    client = get_client()
    try:
        resp = client.futures_create_order(symbol=symbol, side=side,
                                           type='MARKET', quantity=qty)
        logging.info('Market order response: %s', resp)
        print('Order placed:', resp)
    except Exception as e:
        logging.exception('Failed placing market order')
        print('Error:', e)

if __name__ == '__main__':
    if len(sys.argv) < 4:
        print('Usage: python market_orders.py SYMBOL BUY|SELL QUANTITY')
        sys.exit(1)
    symbol = validate_symbol(sys.argv[1])
    side = validate_side(sys.argv[2])
    qty = validate_qty(sys.argv[3])
    place_market_order(symbol, side, qty)
