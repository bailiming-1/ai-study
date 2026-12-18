def review_order(amount, days, is_vip):
    if days>15:
        return "已驳回"
    elif days<=7 and amount<=100:
        return "已自动退款"
    elif days <= 7 and amount <= 300 and is_vip == True:
        return "VIP自动退款"
    else:
        return "待人工复核"

orders = [
    {"order_id": "ORD001", "amount": 59, "days": 2, "is_vip": False, "status": "申请退款"},
    {"order_id": "ORD002", "amount": 250, "days": 3, "is_vip": True, "status": "申请退款"},
    {"order_id": "ORD003", "amount": 250, "days": 3, "is_vip": False, "status": "申请退款"},
    {"order_id": "ORD004", "amount": 40, "days": 20, "is_vip": True, "status": "申请退款"},
]

for order in orders:
    order["status"]=review_order(order["amount"],order["days"],order["is_vip"])
    print(f"订单{order['order_id']}->处理结果：{order['status']}")