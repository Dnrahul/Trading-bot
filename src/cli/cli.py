"""
Command-line interface for the trading bot.
Handles user input, parsing, and delegation to services.
"""
import argparse
from src.services.trading_service import TradingService
from src.config.config import Config
from src.utils.logger import get_logger

logger = get_logger(__name__)

def main():
    parser = argparse.ArgumentParser(description='Binance Futures Trading Bot')
    parser.add_argument('action', choices=['buy', 'sell'], help='Action to perform')
    parser.add_argument('order_type', choices=['market', 'limit'], help='Order type')
    parser.add_argument('symbol', help='Trading pair symbol, e.g., BTCUSDT')
    parser.add_argument('quantity', type=float, help='Quantity to trade')
    parser.add_argument('--price', type=float, help='Price for limit orders')
    
    args = parser.parse_args()
    
    config = Config()
    service = TradingService(config)
    
    try:
        if args.action == 'buy':
            if args.order_type == 'market':
                order = service.place_market_buy(args.symbol, args.quantity)
            else:
                order = service.place_limit_buy(args.symbol, args.quantity, args.price)
        else:
            if args.order_type == 'market':
                order = service.place_market_sell(args.symbol, args.quantity)
            else:
                order = service.place_limit_sell(args.symbol, args.quantity, args.price)
        
        print("Order placed successfully!")
        print(f"Order ID: {order.get('orderId')}")
        print(f"Status: {order.get('status')}")
        print(f"Executed Quantity: {order.get('executedQty')}")
        print(f"Average Price: {order.get('avgPrice')}")
        
        logger.info(f"Order placed: {order}")
    
    except Exception as e:
        print(f"Error: {e}")
        logger.error(f"CLI Error: {e}")

if __name__ == "__main__":
    main()
