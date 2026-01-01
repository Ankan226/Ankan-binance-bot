import argparse
import sys
# Note: When running this file directly, 'from utils' works.
from utils.config import get_client
from utils.logger import setup_logger
from binance.exceptions import BinanceAPIException

logger = setup_logger()

def place_market_order(symbol, side, quantity):
    try:
        client = get_client()
        
        if quantity <= 0:
            logger.error(f"Invalid quantity: {quantity}")
            return

        logger.info(f"Preparing MARKET {side} order: {symbol}, Qty: {quantity}")
        
        order = client.futures_create_order(
            symbol=symbol,
            side=side.upper(),
            type='MARKET',
            quantity=quantity
        )
        
        logger.info(f"SUCCESS: Order {order['orderId']} filled. Status: {order['status']}")
        print(f"Order Details: {order}")

    except BinanceAPIException as e:
        logger.error(f"Binance API Error: {e.message}")
    except Exception as e:
        logger.error(f"Unexpected Error: {str(e)}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Place a Market Order")
    parser.add_argument('symbol', type=str, help="Trading Pair (e.g., BTCUSDT)")
    parser.add_argument('side', type=str, choices=['BUY', 'SELL'], help="Direction")
    parser.add_argument('quantity', type=float, help="Quantity to trade")

    args = parser.parse_args()
    place_market_order(args.symbol, args.side, args.quantity)