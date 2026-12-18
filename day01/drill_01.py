# 1. 建一个学生列表 students，放 4 个字典（包含 "name" 和 "score"，自己编 2 个及格、2 个不及格）
students=[
    {"name":"小明","score":35 },
    {"name":"小红","score":77 },
    {"name":"小力","score":66 },
    {"name":"小蓝","score":55 }
]
# 2. 建一个空列表 fail_names，用来装不及格学生的名字
fail_name=[]
# 3. 用 for 循环逐个拿出列表里的每个学生（注意单复数：for student in students:）
for student in students:
    if student["score"] < 60:
        fail_name.append(student["name"])

print(f"总人数为：{len(students)},不及格名单是{fail_name}")
# 4. 如果这个学生的 score < 60，就把他的 name 加进 fail_names

# 5. 循环结束后，打印不及格名单和总人数（用 len）