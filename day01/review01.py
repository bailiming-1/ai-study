refunds=[35,180,99,520,60]
manual_list=[]
auto_count=[]
actual_total=0
for amount in refunds:
    if amount<=100:
        actual_total +=amount-5
        auto_count.append(amount)
    else:
        manual_list.append(amount)

print(f"自动退款共{len(auto_count)}笔，实际支出：{actual_total}元")
print(f"转人工复核共{len(manual_list)}笔：{manual_list}")