import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url="https://api.deepseek.com",
)
def ask_after_sales(user_message):
    response=client.chat.completions.create(
    model="deepseek-chat",
    messages=[
        {"role":"system","content":"你是一家电子产品企业的专业售后客服,回复简洁礼貌,不超过50字。"},
        {"role":"user","content":user_message}
    ],
    temperature=0.1,
)
    reply = response.choices[0].message.content
    tokens = response.usage.total_tokens

    print(f"本次消耗 Token:{tokens}")
    return reply
complaints = [
    "我买的充电宝充不进电，订单号 ORD001,我要退货！",
    "快递三天没动静了，是不是丢件了？",
    "这个耳机戴着耳朵疼，能七天无理由退吗？",
]

for complaint in complaints:
    reply=ask_after_sales(complaint)
    print(f"客户投诉：{complaint}")
    print(f"AI回复:{reply}")
    print("-"*30)
