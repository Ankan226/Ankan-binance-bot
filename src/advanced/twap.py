import time
import argparse
# CHANGED: Added 'src.' to the imports so it works from the root folder
from src.utils.config import get_client
from src.utils.logger import setup_logger

logger = setup_logger()

def execute_twap(symbol, side, total_quantity, duration_minutes, chunks):
    client = get_client()
    
    # Calculate slice details
    chunk_size = total_quantity / chunks
    delay_seconds = (duration_minutes * 60) / chunks
    
    logger.info(f"STARTING TWAP: {side} {total_quantity} {symbol} | {chunks} chunks over {duration_minutes} mins")
    logger.info(f"Chunk Size: {chunk_size} | Interval: {delay_seconds:.2f}s")

    for i in range(1, chunks + 1):
        try:
            logger.info(f"Executing Chunk {i}/{chunks}...")
            
            # Place small market order
            order = client.futures_create_order(
                symbol=symbol,
                side=side.upper(),
                type='MARKET',
                quantity=round(chunk_size, 3) 
            )
            
            logger.info(f"Chunk {i} Filled: ID {order['orderId']}")
            
            if i < chunks:
                time.sleep(delay_seconds)
                
        except Exception as e:
            logger.error(f"Error on chunk {i}: {e}")
            continue

    logger.info("TWAP Execution Completed.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Execute TWAP Strategy")
    parser.add_argument('--symbol', type=str, required=True)
    parser.add_argument('--side', type=str, choices=['BUY', 'SELL'], required=True)
    parser.add_argument('--qty', type=float, required=True, help="Total Quantity")
    parser.add_argument('--duration', type=int, required=True, help="Duration in minutes")
    parser.add_argument('--chunks', type=int, required=True, help="Number of splits")

    args = parser.parse_args()
    execute_twap(args.symbol, args.side, args.qty, args.duration, args.chunks)