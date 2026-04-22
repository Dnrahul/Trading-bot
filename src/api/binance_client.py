"""
API client for interacting with Binance Futures Testnet.
"""
from binance.client import Client
from src.utils.logger import get_logger
from src.utils.exceptions import APIError

logger = get_logger(__name__)

class BinanceClient:
    def __init__(self, config):
        self.client = Client(config.api_key, config.secret_key, testnet=True)
    
    def place_order(self, symbol, side, order_type, quantity, price=None):
        try:
            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type=order_type,
                quantity=quantity,
                price=price
            )
            logger.info(f'Order placed: {order}')
            return order
        except Exception as e:
            logger.error(f'API Error: {e}')
            raise APIError(f'Failed to place order: {e}')
    
    # Add other methods as needed, e.g., get_balance, cancel_order
