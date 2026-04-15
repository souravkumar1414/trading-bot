import logging

def place_order(client, symbol, side, order_type, quantity, price=None):
    try:
        logging.info(f"Trying order: {symbol} {side} {order_type} qty={quantity} price={price}")

        if order_type == "MARKET":
            order = client.futures_create_order(
                symbol=symbol,
                side=side,
                type="MARKET",
                quantity=quantity
            )

        else:  # LIMIT
            order = client.futures_create_order(
                symbol=symbol,
                side=side,
                type="LIMIT",
                timeInForce="GTC",
                quantity=quantity,
                price=price
            )

        logging.info(f"Order placed successfully: {order}")
        return order

    except Exception as e:
        logging.error(f"Order failed: {str(e)}")
        raise Exception(str(e))
    