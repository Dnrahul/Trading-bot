"""
Custom exceptions for the trading bot.
"""

class TradingBotError(Exception):
    pass

class InvalidOrderError(TradingBotError):
    pass

class APIError(TradingBotError):
    pass
