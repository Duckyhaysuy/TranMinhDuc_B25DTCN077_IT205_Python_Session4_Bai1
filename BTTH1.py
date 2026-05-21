bill_amount = int(input("Nhập tổng tiền hóa đơn ban đầu: "))

if bill_amount >= 500000:
    discount_amount = bill_amount * 10 // 100
else:
    discount_amount = 0

final_amount = bill_amount - discount_amount

print("--- HÓA ĐƠN THANH TOÁN RIKKEI STORE ---")
print(f"Số tiền được giảm giá: {discount_amount} VND")
print(f"Tổng tiền khách phải trả: {final_amount} VND")