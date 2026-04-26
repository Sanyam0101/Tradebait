import logging

logger = logging.getLogger(__name__)

def create_order(client, symbol, side, order_type, quantity, price=None):
    try:
        order_data = {
            "symbol": symbol,
            "side": side,
            "type": order_type,
            "quantity": quantity
        }

        if order_type == "LIMIT":
            order_data["price"] = price
            order_data["timeInForce"] = "GTC"

        logger.info(f"Placing order: {order_data}")
        response = client.place_order(**order_data)
        logger.info(f"Order response: {response}")

        return response

    except Exception as e:
        logger.error(f"Order failed: {e}")
        raise
