import json

records = [
    {"ticket_id": "S001", "staff": "小王", "response_min": 3, "score": 5},
    {"ticket_id": "S002", "staff": "小李", "response_min": 20, "score": 2},
    {"ticket_id": "S003", "staff": "小张", "response_min": 8, "score": 4},
    {"ticket_id": "S004", "staff": "小王", "response_min": 18, "score": 4},
    {"ticket_id": "S005", "staff": "小李", "response_min": 5, "score": 1},
]
def evalute_service(response_min,score):
    if score<=2:
        return "差评预警"
    elif response_min>15:
        return "超时预警"
    elif response_min<=5 and score==5:
        return "优秀服务"
    else:
        return "合格"
for record in records:
    level=evalute_service(record["response_min"],record["score"])
    record["level"]=level

with open("service_report.json","w",encoding="utf-8")as f:
    json.dump(records,f,ensure_ascii=False,indent=2)

try:
    with open("service_report.json","r",encoding="utf-8")as f:
        loaded_records=json.load(f)

    alert_ids=[]
    excellent=0
    for record in loaded_records:
        if record["level"] in ["差评预警","超时预警"]:
           alert_ids.append(record["ticket_id"])
        elif record["level"]=="优秀服务":
            excellent +=1

except FileNotFoundError:
    print("错误：找不到 service_report.json 文件！")

for record in records:
    print(f"{record['ticket_id']}|{record['staff']}|耗时{record['response_min']}分钟|评分{record['score']}->{record['level']}")

print(f"--- 客服考核日报 ---")
print(f"优秀服务共 {excellent} 单")
print(f"需整改工单{len(alert_ids)}单:{alert_ids}")