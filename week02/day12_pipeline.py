import os
import json
import pymysql
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

user_text= input("请输入客户售后诉求：")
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
def get_connection():
    return pymysql.connect(
        host="127.0.0.1",
        port=3306,
        user="root",
        password=os.getenv("MYSQL_PASSWORD"),
        database="after_sales",
        charset="utf8mb4",
        cursorclass=pymysql.cursors.DictCursor,
    )

def get_order(order_id):
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            sql = "SELECT * FROM orders WHERE order_id = %s"
            cursor.execute(sql, (order_id,))
            return cursor.fetchone()
    finally:
        conn.close()

def update_order_status(order_id, new_status):
    conn = get_connection()
    try:
        with conn.cursor() as cursor:
            sql = "UPDATE orders SET status = %s WHERE order_id = %s"
            cursor.execute(sql, (new_status, order_id))
        conn.commit()
    finally:
        conn.close()
data, tokens=parse_complaint(user_text)
if data["order_id"] is None:
    print(f"请您补充订单号")
else:
    order=get_order(data["order_id"])
    if order is None:
        print(f"数据库里查无此单，请核对订单号！")
    else:
        print("查到订单详情：", order)
        if data["emotion"]=="愤怒" or order["refund_count"]>=5:
            new_status="高风险转人工"
        elif order["signed_days"] > 15:
            new_status="已驳回"
        elif order["signed_days"] <= 7 and order["amount"] <= 100:
            new_status="已自动退款"
        else:
            new_status="待人工复核"
        update_order_status(order["order_id"], new_status)
        print(f"✅ 已将订单 {order['order_id']} 的数据库状态更新为：{new_status}")
                  