import json
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client=OpenAI(
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url="https://api.deepseek.com",
)

SYSTEM_PROMPT = """
你是企业售后工单解析助手。请从客户投诉中提取信息，严格以 JSON 格式输出，必须包含以下 4 个字段：
- order_id: 订单号字符串，如果客户没提订单号，填 null
- intent: 诉求类型，只能从 ["退款", "换货", "催物流", "其他"] 中选一个
- emotion: 客户情绪，只能从 ["平和", "不满", "愤怒"] 中选一个
- summary: 用不超过 15 个字概括问题
"""
def parse_complaint(user_message):
    response=client.chat.completions.create(
        model="deepseek-chat",
        messages=[
            {"role":"system","content":SYSTEM_PROMPT},
            {"role":"user","content":user_message},
        ],
        response_format={"type":"json_object"},
        temperature=0,
    )
    raw_text = response.choices[0].message.content
    tokens = response.usage.total_tokens
    data = json.loads(raw_text)
    return data,tokens
complaints = [
    "订单 ORD001 的数据线断了，麻烦帮我换一条新的，谢谢。",
    "太气人了！订单 ORD002 充不进电，我要退钱，不退我就打 12315 举报！",
    "我的快递三天没动静了，帮我查查到哪了。",
]
total_token=0
urgent_orders=[]
for complaint in complaints:
    data,tokens=parse_complaint(complaint)
    total_token +=tokens
    print(f"订单号：{data['order_id']} 诉求：{data['intent']} 情绪:{data['emotion']} 消耗Token:{total_token}")
    if data["emotion"]=="愤怒":
        urgent_orders.append(data["order_id"])
        print(f"⚠️ 触发高危安抚预警：立即转人工高优处理！")
    elif data["order_id"] is None:
        print(f"💬 缺少订单号：自动回复请客户补充订单号。")
    else:
        print(f"✅ 信息完整：进入自动查库审核流程。")
print(f"Token总消耗：{total_token}")
print(urgent_orders)