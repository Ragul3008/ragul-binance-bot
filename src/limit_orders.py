"""limit_orders.py
CLI to place a limit order:
  python src/limit_orders.py BTCUSDT BUY 0.001 42000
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

def validate_price(p):
    try:
        pd = Decimal(p)
    except InvalidOperation:
        raise ValueError('price must be numeric')
    if pd <= 0:
        raise ValueError('price must be > 0')
    return str(pd)

def place_limit_order(symbol, side, qty, price):
    client = get_client()
    try:
        resp = client.futures_create_order(
            symbol=symbol, side=side, type='LIMIT',
            quantity=qty, price=price, timeInForce='GTC'
        )
        logging.info('Limit order response: %s', resp)
        print('Order placed:', resp)
    except Exception as e:
        logging.exception('Failed placing limit order')
        print('Error:', e)

if __name__ == '__main__':
    if len(sys.argv) < 5:
        print('Usage: python limit_orders.py SYMBOL BUY|SELL QUANTITY PRICE')
        sys.exit(1)
    symbol = validate_symbol(sys.argv[1])
    side = validate_side(sys.argv[2])
    qty = validate_qty(sys.argv[3])
    price = validate_price(sys.argv[4])
    place_limit_order(symbol, side, qty, price)
