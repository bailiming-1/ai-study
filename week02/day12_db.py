import os
import pymysql
from dotenv import load_dotenv

load_dotenv()

def get_connection():
    return pymysql.connect(
        host="127.0.0.1",
        port=3306,
        user="root",
        passwd=os.getenv("MYSQL_PASSWORD"),
        database="after_sales",
        charset="utf8mb4",
        cursorclass=pymysql.cursors.DictCursor,
    )

def get_order(order_id):
    conn=get_connection()
    try:
        with conn.cursor() as cursor:
            sql="SELECT * FROM orders WHERE order_id = %s"
            cursor.execute(sql,(order_id)),
            return  cursor.fetchone()
    finally:
        conn.close()

def update_order_status(order_id,new_status):
    conn=get_connection()
    try:
        with conn.cursor() as cursor:
            sql="UPDATE orders SET status %s WHERE order_id=%s"
            cursor.execute(sql,(new_status,order_id))
        conn.commit()
    finally:
        conn.close()

order=get_order("ORD003")
print("从MYSQL查到订单:",order)