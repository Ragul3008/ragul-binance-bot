"""oco.py
Example OCO (one-cancels-the-other) implementation using Binance Futures:
This script demonstrates the concept by placing two orders: a take-profit limit and a stop-limit.
When either executes, the other should be canceled programmatically.
NOTE: Binance Futures API does not have a single OCO endpoint like spot; you must manage it yourself.
"""
import logging, time
from client import get_client

logging.basicConfig(filename='../../bot.log', level=logging.INFO,
                    format='%(asctime)s %(levelname)s: %(message)s')

def place_oco(symbol, side, qty, take_profit_price, stop_price, stop_limit_price):
    client = get_client()
    try:
        # 1) Place take-profit limit order
        tp = client.futures_create_order(
            symbol=symbol, side=side, type='LIMIT', price=str(take_profit_price),
            quantity=qty, timeInForce='GTC'
        )
        logging.info('Placed TP order: %s', tp)

        # 2) Place stop-limit (stopPrice triggers a LIMIT order)
        sl_side = 'SELL' if side=='BUY' else 'BUY'
        sl = client.futures_create_order(
            symbol=symbol, side=sl_side, type='STOP',
            quantity=qty, stopPrice=str(stop_price), price=str(stop_limit_price),
            timeInForce='GTC'
        )
        logging.info('Placed SL order: %s', sl)

        print('TP order id:', tp.get('orderId'), 'SL order id:', sl.get('orderId'))
        # A production bot would subscribe to executions (websocket) and cancel the counter-order when one fills.
    except Exception as e:
        logging.exception('OCO placement failed')
        print('Error:', e)

if __name__ == '__main__':
    # simple demo values; in production parse CLI args and validate
    place_oco('BTCUSDT', 'BUY', 0.001, 50000, 49000, 48900)
