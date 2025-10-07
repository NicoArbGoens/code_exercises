people = [
    {"name": "Alice", "age": 25},
    {"name": "Bob", "age": 30},
    {"name": "Charlie", "age": 22},
    {"name": "Diana", "age": 27}
]
old_people_2=[]
young_people2=[]

for dic in people:
    if dic['age']<25:
        young_people2.append(dic['name'])
  #      print(dic['name']+" is young")
    else:
        old_people_2.append(dic['name'])
  #      print(dic['name']+" is adult")

print(old_people_2)

old_people=[x['name'] for x in people if x['age']>25]
young_people=[x['name'] for x in people if x['age']>25]

#for p in people:
 #   print(f"{p['name']} is {'young' if p['age'] < 25 else 'adult'}")

trades = [
    {"side": "BUY", "quantity": 100, "price": 10},
    {"side": "SELL", "quantity": 50, "price": 12},
    {"side": "BUY", "quantity": 70, "price": 11},
    {"side": "SELL", "quantity": 80, "price": 13}
]

net_position=sum(x['quantity'] for x in trades if x['side']=="BUY")-sum(x['quantity'] for x in trades if x['side']=="SELL")
cashflow=sum(x['quantity']*x['price'] for x in trades if x['side']=="SELL")-sum(x['quantity']*x['price'] for x in trades if x['side']=="BUY")

print(f"Net Position: {net_position}",f"Total cash flow: {cashflow}")

net_position_loop=0
cashflow_loop=0

for trade in trades:
    qntity=trade['quantity']
    price=trade['price']

    if trade['side']=='BUY':
        net_position_loop+=qntity
        cashflow_loop-=qntity*price
    else:
        net_position_loop-=qntity
        cashflow_loop+=qntity*price

print(net_position_loop,cashflow_loop)  
