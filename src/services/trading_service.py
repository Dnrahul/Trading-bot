"""
Trading service for handling business logic of placing orders.
"""
from src.api.binance_client import BinanceClient
from src.utils.logger import get_logger
from src.utils.validators import validate_order_params
from src.utils.exceptions import InvalidOrderError

logger = get_logger(__name__)

class TradingService:
    def __init__(self, config):
        self.client = BinanceClient(config)
    
    def place_market_buy(self, symbol, quantity):
        validate_order_params(symbol, quantity)
        logger.info(f'Placing market buy for {quantity} {symbol}')
        return self.client.place_order(symbol, 'BUY', 'MARKET', quantity)
    
    def place_limit_buy(self, symbol, quantity, price):
        validate_order_params(symbol, quantity, price)
        logger.info(f'Placing limit buy for {quantity} {symbol} at {price}')
        return self.client.place_order(symbol, 'BUY', 'LIMIT', quantity, price)
    
    def place_market_sell(self, symbol, quantity):
        validate_order_params(symbol, quantity)
        logger.info(f'Placing market sell for {quantity} {symbol}')
        return self.client.place_order(symbol, 'SELL', 'MARKET', quantity)
    
    def place_limit_sell(self, symbol, quantity, price):
        validate_order_params(symbol, quantity, price)
        logger.info(f'Placing limit sell for {quantity} {symbol} at {price}')
        return self.client.place_order(symbol, 'SELL', 'LIMIT', quantity, price)
