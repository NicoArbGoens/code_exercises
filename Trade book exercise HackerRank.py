from collections import deque

# hard-coded trades
trades = [
    {"timestamp": 1, "side": "BUY", "quantity": 100, "price": 10.0},
    {"timestamp": 2, "side": "SELL", "quantity": 50, "price": 10.0},
    {"timestamp": 3, "side": "SELL", "quantity": 50, "price": 10.0},
    {"timestamp": 4, "side": "BUY", "quantity": 100, "price": 10.5},
    {"timestamp": 5, "side": "SELL", "quantity": 100, "price": 10.5},
]

# order books
buy_orders = {}
sell_orders = {}
executions = []

for trade in trades:
    ts, side, qty, price = trade["timestamp"], trade["side"], trade["quantity"], trade["price"]

    if side == "BUY":
        # try to match with sell orders at same price
        if price in sell_orders:
            sell_queue = sell_orders[price]
            while qty > 0 and sell_queue:
                sell_order = sell_queue[0]
                match_qty = min(qty, sell_order["quantity"])
                executions.append((ts, match_qty, price))
                qty -= match_qty
                sell_order["quantity"] -= match_qty
                if sell_order["quantity"] == 0:
                    sell_queue.popleft()
            if not sell_queue:
                del sell_orders[price]
        # leftover goes into buy book
        if qty > 0:
            buy_orders.setdefault(price, deque()).append({"timestamp": ts, "quantity": qty})

    else:  # SELL
        # try to match with buy orders at same price
        if price in buy_orders:
            buy_queue = buy_orders[price]
            while qty > 0 and buy_queue:
                buy_order = buy_queue[0]
                match_qty = min(qty, buy_order["quantity"])
                executions.append((ts, match_qty, price))
                qty -= match_qty
                buy_order["quantity"] -= match_qty
                if buy_order["quantity"] == 0:
                    buy_queue.popleft()
            if not buy_queue:
                del buy_orders[price]
        # leftover goes into sell book
        if qty > 0:
            sell_orders.setdefault(price, deque()).append({"timestamp": ts, "quantity": qty})

# Output
for e in executions:
    print(e[0], e[1], e[2])
