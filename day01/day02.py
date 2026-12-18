amount=float(input("请输入订单金额："))
days=int(input("请输入已签收天数："))
is_vip=input("是否是VIP用户(输入y或n):")
if days>15:
    print("审核结果：已超15天售后期限，自动驳回。")
elif days<=7 and amount<=100:
    print("审核结果：符合自动退款条件，系统已自动通过！")
elif days<=7 and amount<=300 and is_vip=="y":
    print("审核结果：VIP专属通道，系统自动同意退款！")
else:
    print("审核结果：触发人工风控，已转人工客服审批。")