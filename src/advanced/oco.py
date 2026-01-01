import argparse
from utils.config import get_client
from utils.logger import setup_logger

logger = setup_logger()

def place_oco_orders(symbol, quantity, take_profit_price, stop_loss_price):
    """
    Simulates OCO for Futures: Places a TP (Limit) and SL (Stop Market).
    Note: In a real bot, you would need a loop to monitor one filling and cancel the other.
    """
    client = get_client()
    try:
        # Assuming we are LONG (Buying), so TP/SL are Sells.
        # Logic would need to be inverted for Short positions.
        side = "SELL" 
        
        logger.info(f"Placing OCO Pair for Long Position on {symbol}")

        # 1. Take Profit Order (Limit)
        tp_order = client.futures_create_order(
            symbol=symbol,
            side=side,
            type='LIMIT',
            timeInForce='GTC',
            quantity=quantity,
            price=str(take_profit_price)
        )
        logger.info(f"Take Profit Placed: {tp_order['orderId']} @ {take_profit_price}")

        # 2. Stop Loss Order (Stop Market)
        sl_order = client.futures_create_order(
            symbol=symbol,
            side=side,
            type='STOP_MARKET',
            stopPrice=str(stop_loss_price),
            closePosition=True # Reduces position only
        )
        logger.info(f"Stop Loss Placed: {sl_order['orderId']} @ {stop_loss_price}")
        
        print("OCO Orders Placed Successfully. Monitor filled status to cancel opposite order.")

    except Exception as e:
        logger.error(f"OCO Placement Failed: {e}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Place OCO (TP/SL) Orders")
    parser.add_argument('--symbol', type=str, required=True)
    parser.add_argument('--qty', type=float, required=True)
    parser.add_argument('--tp', type=float, required=True, help="Take Profit Price")
    parser.add_argument('--sl', type=float, required=True, help="Stop Loss Price")

    args = parser.parse_args()
    place_oco_orders(args.symbol, args.qty, args.tp, args.sl)