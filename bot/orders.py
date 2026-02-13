import logging

logger = logging.getLogger(__name__)


class OrderService:
    def __init__(self, client):
        self.client = client

    def create_order(self, symbol, side, order_type, quantity, price=None):
        params = {
            "symbol": symbol.upper(),
            "side": side,
            "type": order_type,
            "quantity": quantity,
        }

        if order_type == "LIMIT":
            params.update({
                "price": price,
                "timeInForce": "GTC"
            })

        response = self.client.place_order(**params)
        return response
