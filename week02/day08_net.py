import os
import requests
from dotenv import load_dotenv

load_dotenv()
key=os.getenv("MY_SECRET_KEY")
print("读取测试密钥：", key)

response = requests.get("https://api.github.com/users/bailiming-1", timeout=10)
if response.status_code == 200:
    data = response.json()
    print(f"我的用户名:{data["login"]}")
    print(f"公开仓库数：{data["public_repos"]}")
    print(f"主页链接：{data["html_url"]}")
else:
   print(f"请求失败，状态码：{response.status_code}")