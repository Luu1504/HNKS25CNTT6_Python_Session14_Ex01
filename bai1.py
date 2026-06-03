# Hàm tính tổng tiền đơn hàng và trả về kết quả
def calculate_final_price(price, discount, shipping_fee):
    total = price - (price * discount) + shipping_fee
    return total

# Gọi hàm với thứ tự tham số chính xác: price, discount, shipping_fee
order_total = calculate_final_price(100000, 0.1, 15000)

# Hệ thống cộng thêm 5000 phí đóng gói vào tổng tiền đơn hàng đã nhận từ hàm
final_payment = order_total + 5000

# In ra kết quả thanh toán cuối cùng của khách hàng
print(f"Khách hàng cần thanh toán: {final_payment}")