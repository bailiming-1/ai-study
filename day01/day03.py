amounts=[49,120,88,350,19.9,260]
auto_pass=[]
manual_review=[]
manual_tatal =0
for amount in amounts:
    if amount<=100:
             auto_pass.append(amount)
    else:
            manual_review.append(amount)
            manual_tatal +=amount

    
print(f"自动通过({len(auto_pass)}笔)：{auto_pass}")
print(f"人工复合({len(manual_review)}笔)：{manual_review}")
print(f"人工复合总金额：{manual_tatal}元")

