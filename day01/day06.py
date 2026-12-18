import json

orders = [
    {"order_id": "ORD001", "amount": 59, "status": "已自动退款"},
    {"order_id": "ORD002", "amount": 250, "status": "VIP自动退款"},
    {"order_id": "ORD003", "amount": 250, "status": "待人工复核"},
    {"order_id": "ORD004", "amount": 40, "status": "已驳回"},
]
with open("orders.json","w",encoding="utf-8") as f:
    json.dump(orders,f,ensure_ascii=False,indent=2)

print("写入成功！")
with open("orders.json","r",encoding="utf-8") as f:
    loader_orders=json.load(f)

print(f"已从 orders.json 成功读取{len(loader_orders)}笔订单")
pending_ids =[]
for order in  loader_orders:
    if order["status"]=="待人工复核":
        pending_ids.append(order["order_id"])

print(f"待人工复核共{len(pending_ids)}笔，订单号：{pending_ids}")