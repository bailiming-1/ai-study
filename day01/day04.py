orders=[
    {"order_id":"001", "amount":59,"days":2,"status":"申请退款"},
    {"order_id":"002", "amount":299,"days":4,"status":"申请退款"},
    {"order_id":"003", "amount":45,"days":20,"status":"申请退款"}  ]
for order in orders:
    if order['days']<=7 and order['amount']<=100:
        order["status"]="已自动退款"
    elif order['days']>15:
        order["status"]="已驳回"
    else:
        order["status"]="待人工审核"

    print(f"订单{order['order_id']},金额{order['amount']}元，签收{order['days']}天->处理结果:{order['status']}")