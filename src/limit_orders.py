import argparse
from utils.config import get_client
from utils.logger import setup_logger
from binance.exceptions import BinanceAPIException

logger = setup_logger()

def place_limit_order(symbol, side, quantity, price):
    try:
        client = get_client()

        # Validation
        if quantity <= 0 or price <= 0:
            logger.error("Quantity and Price must be positive.")
            return

        logger.info(f"Preparing LIMIT {side} order: {symbol}, Qty: {quantity} @ {price}")

        # API Call
        order = client.futures_create_order(
            symbol=symbol,
            side=side.upper(),
            type='LIMIT',
            timeInForce='GTC',  # Good Till Cancelled
            quantity=quantity,
            price=str(price)
        )

        logger.info(f"SUCCESS: Limit Order {order['orderId']} placed. Status: {order['status']}")
        print(f"Order Details: {order}")

    except BinanceAPIException as e:
        logger.error(f"Binance API Error: {e.message}")
    except Exception as e:
        logger.error(f"Unexpected Error: {str(e)}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Place a Limit Order")
    parser.add_argument('symbol', type=str, help="Trading Pair (e.g., BTCUSDT)")
    parser.add_argument('side', type=str, choices=['BUY', 'SELL'], help="Direction")
    parser.add_argument('quantity', type=float, help="Quantity to trade")
    parser.add_argument('price', type=float, help="Limit Price")

    args = parser.parse_args()
    place_limit_order(args.symbol, args.side, args.quantity, args.price)