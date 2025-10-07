trades = [
    {"side": "BUY", "quantity": 100, "price": 10},
    {"side": "BUY", "quantity": 50, "price": 12},
    {"side": "SELL", "quantity": 80, "price": 15},
    {"side": "BUY", "quantity": 70, "price": 11},
    {"side": "SELL", "quantity": 60, "price": 14},
]

net_position=0
buy_queue=[]


for trade in trades:
    side=trade['side']
    if side=='BUY':
        buy_price=trade['price']
        buy_qntity=trade['quantity']
        buy_queue.append({'quantity': trade['quantity'], 'price': trade['price']})
        net_position+=buy_qntity
        trade['net_position']=net_position
        trade['PnL']=0
    else:
        sell_price=trade['price']
        sell_qntity=trade['quantity']
        net_position-=sell_qntity
        trade['net_position']=net_position
        PnL=0
        
        while sell_qntity>0:
            buy_trade=buy_queue[0]
            available_quantity=buy_trade['quantity']
            if sell_qntity >= available_quantity:
                PnL+=(sell_price-buy_trade['price'])*available_quantity
                buy_queue.pop(0)
                sell_qntity-=available_quantity

            else:
                PnL+=(sell_price-buy_trade['price'])*sell_qntity
                buy_trade['quantity']-=sell_qntity
                sell_qntity=0
                trade['PnL']=PnL
print(trades)

from tabulate import tabulate

headers = ["Side", "Quantity", "Price", "Net Position", "PnL"]
rows = [(t["side"], t["quantity"], t["price"], t["net_position"], t["PnL"]) for t in trades]

print(tabulate(rows, headers=headers, tablefmt="pretty"))
