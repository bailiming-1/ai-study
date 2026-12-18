packages=[
    {"pkg_id":"001","status":"正常"},
    {"pkg_id":"002","status":"破损"},
    {"pkg_id":"003","status":"超时"},
    {"pkg_id":"004","status":"丢件"},
    {"pkg_id":"005","status":"正常"},
    {"pkg_id":"006","status":"破损"}
]
normal=0
abnormal=[]
timeout=[]
for package in packages:
    if package["status"]=="正常":
        normal +=1
    elif package["status"] in ["破损","丢件"]:
        abnormal.append(package["pkg_id"])
    else:
        timeout.append(package["pkg_id"])

print(f"正常包裹共{normal}个")
print(f"严重异常包裹{len(abnormal)}个:{abnormal}")
print(f"超时包裹{timeout}")