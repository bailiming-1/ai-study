import json
tickets = [
    {"ticket_id": "TK001", "product": "数据线", "amount": 39,
     "days": 3, "is_vip": False, "refund_count": 1},
    {"ticket_id": "TK002", "product": "蓝牙耳机", "amount": 260,
      "days": 4, "is_vip": True, "refund_count": 1},
    {"ticket_id": "TK003", "product": "机械键盘", "amount": 280,
      "days": 2, "is_vip": True, "refund_count": 6},
    {"ticket_id": "TK004", "product": "充电宝", "amount": 89,
      "days": 18, "is_vip": False, "refund_count": 0},
    {"ticket_id": "TK005", "product": "智能手表", "amount": 599,
      "days": 5, "is_vip": True, "refund_count": 1},
]
def judge_ticket(amount,days,is_vip,refund_count):
    if days>15:
        return "已驳回"
    elif refund_count>=5:
        return "高风险转人工"
    elif days<=7 and amount<=100:
        return "自动退款"
    elif days<=7 and amount<=300 and is_vip==True:
        return "VIP自动退款"
    else:
        return "待人工复核"
for ticket in tickets:
    ticket["result"]=judge_ticket(ticket["amount"],
    ticket["days"],ticket["is_vip"],ticket["refund_count"])
    
    if ticket["result"]in["自动退款","VIP自动退款"]:
        ticket["actual_refund"]=ticket["amount"]-5
    else:
        ticket["actual_refund"]=0
with open ("week1_result.json","w",encoding="utf-8") as f:
    json.dump(tickets,f,ensure_ascii=False,indent=2)

try:
    with open("week1_result.json","r",encoding="utf-8")as f:
        save_tickets=json.load(f)
except FileNotFoundError:
    print("错误！找不到 week1_result.json 文件！")

auto_count=0
auto_total=0
manual_ids=[]
rejected_count=0
for ticket in save_tickets:
    if ticket["result"]in ["自动退款", "VIP自动退款"]:
        auto_count +=1
        auto_total +=ticket["actual_refund"]
    elif ticket["result"] in ["高风险转人工", "待人工复核"]:
        manual_ids.append(ticket["ticket_id"])
    else:
        rejected_count +=1
for ticket in save_tickets:
    print(f"{ticket['ticket_id']}|{ticket['product']}|{ticket['result']}|实退{ticket['actual_refund']}|")
print("--- 今日售后日报 ---")
print(f"自动退款共：{auto_count}笔,实际总支出：{auto_total}元")
print(f"需人工介入共{len(manual_ids)}笔:{manual_ids}")
