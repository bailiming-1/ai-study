import os 
import pymysql
from dotenv import load_dotenv
from fastapi import FastAPI
from pydantic import BaseModel
import json
from openai import OpenAI
from pydantic import BaseModel

class ComplaintRequest(BaseModel):
    message: str
load_dotenv()
app=FastAPI(title="企业智能售后服务系统 API")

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

@app.get("/")
def home():
    return{"message":"智能售后服务系统运行正常！"}
@app.get("/orders/{order_id}")
def query_order(order_id:str):
    conn=get_connection()
    try:
        with conn.cursor() as cursor:
            cursor.execute("SELECT * FROM orders WHERE order_id = %s", (order_id,))
            order=cursor.fetchone()
    finally:
        conn.close()

    if order is None:
        return{"ok":False,"error":f"查无此单：{order_id}"}
    return {"ok":True,"order":order}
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
@app.post("/after-sales")
def handle_after_sales(req: ComplaintRequest):
    # 1. 取出客户投诉文本：user_text = req.message
    user_text=req.message
    data, tokens=parse_complaint(user_text) 
    # 2. 调用 parse_complaint(user_text) 解析出 data 和 tokens
    
    # 3. 如果 order_id 为空，直接 return {"ok": False, "reply": "请补充订单号"}
    if data["order_id"] is None:
        return {"ok": False, "reply": "请补充订单号"}
    #  4. 查 MySQL 订单，如果查不到，直接 return {"ok": False, "reply": "查无此单"}
    order = get_order(data["order_id"])
    if order is None:
        return {"ok": False, "reply": f"查无此单：{data['order_id']}"}
    # 5. 跑风控规则算出 new_status，调用 update_order_status 更新数据库
    if data["emotion"] == "愤怒" or order["refund_count"] >= 5:
        new_status = "高风险转人工"
    elif order["signed_days"] > 15:
        new_status = "已驳回"
    elif order["signed_days"] <= 7 and order["amount"] <= 100:
        new_status = "已自动退款"
    else:
        new_status = "待人工复核"

    update_order_status(order["order_id"], new_status)
    # 6. return {"ok": True, "order_id": ..., "emotion": ..., "new_status": ..., "tokens": tokens}
    return {
    "ok": True,
    "order_id": order["order_id"],
    "emotion": data["emotion"],
    "new_status": new_status,
    "tokens": tokens,
}