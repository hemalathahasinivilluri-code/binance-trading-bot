import logging
from binance.enums import TIME_IN_FORCE_GTC


def place_order(client, symbol, side, order_type, quantity, price=None):
    params = {
        "symbol": symbol,
        "side": side,
        "type": order_type,
        "quantity": quantity
    }

    # LIMIT order ki price and timeInForce compulsory
    if order_type == "LIMIT":
        params["price"] = price
        params["timeInForce"] = TIME_IN_FORCE_GTC

    logging.info(f"Order Request: {params}")

    response = client.futures_create_order(**params)

    logging.info(f"Order Response: {response}")

    return response