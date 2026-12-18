import json
ticket={"ticket_id":"T001","issue":"耳机没声音","urgent":True}
with open("ticket.json","w",encoding="utf-8") as f:
    json.dump(ticket,f,ensure_ascii=False,indent=2)
with open("ticket.json","r",encoding="utf-8") as f:
    data=json.load(f)
    print(f"读取工单：{data['ticket_id']},问题：{data['issue']}")