product_name ="蓝牙耳机"
order_id="ORD20261212001"
shipping_fee=12
packaging_fee=5
price=299
coupon=30
final_price=price-coupon+shipping_fee
refund_amount=final_price-shipping_fee-packaging_fee
print(f"订单：{order_id},下单总付款:{final_price}元")
print(f"审核通过，最终应退金额：{refund_amount}元")