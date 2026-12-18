import json
def check_user_risk(refund_count):
    if refund_count>=5:
        return "高风险"
    elif refund_count>=3:
        return "中风险"
    else :
        return "正常"
users = [
    {"user_id": "U001", "refund_count": 1},
    {"user_id": "U002", "refund_count": 3},
    {"user_id": "U003", "refund_count": 6},
]
for user in users:
    user["risk_level"]=check_user_risk(user["refund_count"])

with open("users_risk.json","w",encoding="utf-8") as f:
    json.dump(users,f,ensure_ascii=False,indent=2)
with open("users_risk.json","r",encoding="utf-8") as f:
    loded_users=json.load(f)

print(f"已读取{len(loded_users)}位用户风控数据")
high_risk_ids=[]
for user in loded_users:
    if user["risk_level"]=="高风险":
        high_risk_ids.append(user["user_id"])
print(f"高风险用户{len(high_risk_ids)}位:{high_risk_ids}")
