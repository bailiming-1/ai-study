returns = [
    {"order_id": "R001", "weight": 0.8},
    {"order_id": "R002", "weight": 2.5},
    {"order_id": "R003", "weight": 6.0},
    {"order_id": "R004", "weight": 1.0},
]
def calc_fee(weight):
    if weight<=1:
        return 8
    elif weight<=5:
        return 15
    else:
        return 30

total_fee=0
for item in returns:
    fee=calc_fee(item["weight"])
    item["fee"]=fee
    total_fee +=item["fee"]
    print(f"{item["order_id"]},重量{item["weight"]}Kg->运费{item['fee']}")
print(f"总运费{total_fee}")