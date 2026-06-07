# PHẦN 1: PHÂN TÍCH LỖI VÀ GIẢI THÍCH

# Câu 1: Theo vị trí truyền tham số trong dòng gọi hàm:
# Giá trị 15000 đang bị gán sai vào tham số 'discount'.
# Giá trị 0.1 đang bị gán sai vào tham số 'shipping_fee'.

# Câu 2: Sai lệch công thức toán học:
# Do gán sai, phép toán chạy trong hàm biến thành: 100000 - (100000 * 15000) + 0.1
# Phép nhân (price * discount) lấy 100000 nhân với 15000 tạo ra số trừ khổng lồ là 1,500,000,000.
# Khi lấy giá gốc nhỏ trừ đi số này, kết quả bị âm nặng thành: -1,499,899,999.9

# Câu 3: Nguyên nhân lỗi TypeError tại dòng cộng phí đóng gói:
# Do chương trình thực hiện phép tính cộng giữa một bên là kiểu 'NoneType' 
# và một bên là kiểu số nguyên 'int' (5000). Python không hỗ trợ phép toán hỗn hợp này.

# Câu 4: Giá trị của biến order_total và lý do:
# Biến order_total đang mang giá trị 'None'.
# Lý do: Hàm calculate_final_price chỉ dùng lệnh hiển thị print() mà không sử dụng 
# từ khóa 'return' để trả dữ liệu về. Mặc định trong Python, hàm không có return sẽ trả về None.

# Câu 5: Sự khác biệt giữa print và return trong hàm:
# print(total): Chỉ xuất giá trị ra màn hình để người dùng đọc, dữ liệu bị giữ lại tại console, 
# các phân hệ code khác của chương trình không thể lấy giá trị này để tính toán tiếp.
# return total: Thoát hàm và đẩy giá trị ra ngoài, giúp nơi gọi hàm hứng được dữ liệu, 
# gán vào biến khác hoặc tham gia vào các phép tính toán kế tiếp.

# Câu 6: Cách sửa đổi hàm:
# Xóa bỏ dòng lệnh print() hiển thị tổng tiền bên trong hàm đi để tuân thủ yêu cầu output đầu ra.
# Thêm từ khóa 'return total' ở cuối hàm để trả về giá trị thực sau khi tính toán.
# Khi gọi hàm, truyền các đối số theo đúng thứ tự thiết kế: (price, discount, shipping_fee).


# PHẦN 2: SỬA LỖI VÀ TRIỂN KHAI CODE PYTHON HOÀN CHỈNH

def calculate_final_price(price, discount, shipping_fee):
    total = price - (price * discount) + shipping_fee
    return total

order_total = calculate_final_price(100000, 0.1, 15000)

final_payment = order_total + 5000

print("Khách hàng cần thanh toán:", final_payment)