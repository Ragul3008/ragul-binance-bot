"""twap.py
Simple TWAP implementation: split a large order into N equal slices and place them at regular intervals.
This is a blocking simple demo (sleep-based). In production use async scheduling or cron-like jobs.
"""
import time, logging
from client import get_client

logging.basicConfig(filename='../../bot.log', level=logging.INFO,
                    format='%(asctime)s %(levelname)s: %(message)s')

def twap(symbol, side, total_qty, slices=5, interval_seconds=30):
    client = get_client()
    slice_qty = total_qty / slices
    for i in range(slices):
        try:
            resp = client.futures_create_order(
                symbol=symbol, side=side, type='MARKET', quantity=slice_qty
            )
            logging.info('TWAP slice %d placed: %s', i+1, resp)
            print('Slice', i+1, 'resp', resp)
        except Exception as e:
            logging.exception('TWAP slice failed')
            print('Error placing slice', i+1, e)
        time.sleep(interval_seconds)

if __name__ == '__main__':
    twap('BTCUSDT', 'BUY', total_qty=0.005, slices=5, interval_seconds=10)
