"""
Input validation utilities.
"""
from src.utils.exceptions import InvalidOrderError

def validate_order_params(symbol, quantity, price=None):
    if not symbol or not isinstance(symbol, str):
        raise InvalidOrderError('Invalid symbol')
    if not isinstance(quantity, (int, float)) or quantity <= 0:
        raise InvalidOrderError('Invalid quantity')
    if price is not None and (not isinstance(price, (int, float)) or price <= 0):
        raise InvalidOrderError('Invalid price')
