def validate_order(symbol, side, order_type, quantity, price):

    if not symbol:
        raise Exception("Symbol is required (like BTCUSDT)")

    if side not in ["BUY", "SELL"]:
        raise Exception("Side should be BUY or SELL")

    if order_type not in ["MARKET", "LIMIT"]:
        raise Exception("Type should be MARKET or LIMIT")

    if quantity <= 0:
        raise Exception("Quantity must be greater than 0")

    # limit specific check
    if order_type == "LIMIT":
        if price is None or price <= 0:
            raise Exception("LIMIT order needs a valid price")

    # market shouldn't have price
    if order_type == "MARKET" and price is not None:
        raise Exception("MARKET order doesn't need price")