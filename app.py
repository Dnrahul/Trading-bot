import streamlit as st
from src.services.trading_service import TradingService
from src.config.config import Config
from src.utils.logger import get_logger

logger = get_logger(__name__)

st.title("Binance Futures Trading Bot")

st.markdown("Place MARKET or LIMIT orders on Binance Futures Testnet.")

# Input fields
symbol = st.text_input("Symbol", value="BTCUSDT", help="Trading pair, e.g., BTCUSDT")
side = st.selectbox("Side", ["BUY", "SELL"], help="Buy or sell order")
order_type = st.selectbox("Order Type", ["MARKET", "LIMIT"], help="Market for immediate execution, Limit for specified price")
quantity = st.number_input("Quantity", min_value=0.001, step=0.001, format="%.3f", help="Amount to trade")

price = None
if order_type == "LIMIT":
    price = st.number_input("Price", min_value=0.01, step=0.01, format="%.2f", help="Limit price for the order")

# Place Order button
if st.button("Place Order"):
    try:
        # Load config
        config = Config()
        service = TradingService(config)
        
        # Show order summary
        summary = f"Placing {order_type} {side} order: {quantity} {symbol}"
        if price:
            summary += f" at {price}"
        st.info(summary)
        
        # Place the order
        if side == "BUY":
            if order_type == "MARKET":
                order = service.place_market_buy(symbol, quantity)
            else:
                order = service.place_limit_buy(symbol, quantity, price)
        else:
            if order_type == "MARKET":
                order = service.place_market_sell(symbol, quantity)
            else:
                order = service.place_limit_sell(symbol, quantity, price)
        
        # Display order response
        st.success("Order placed successfully!")
        st.json({
            "orderId": order.get("orderId"),
            "status": order.get("status"),
            "executedQty": order.get("executedQty"),
            "avgPrice": order.get("avgPrice")
        })
        
        logger.info(f"Order placed: {order}")
    
    except Exception as e:
        st.error(f"Failed to place order: {str(e)}")
        logger.error(f"UI Error: {e}")

st.markdown("---")
st.markdown("**Note:** Ensure your .env file has valid Binance Testnet API keys.")
