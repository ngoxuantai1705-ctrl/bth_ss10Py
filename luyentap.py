cart_items = [
         ["P001", "Dien thoai iPhone 15", 1, 25000000],
         ["P002", "Op lung Silicon", 2, 150000]
]
while True:
    try:
        choice = int(input("""
==========================================
     SHOPEE CART MANAGEMENT SYSTEM
==========================================
1. Xem chi tiết giỏ hàng & Tính tổng tiền
2. Thêm sản phẩm mới / Cộng dồn số lượng
3. Cập nhật số lượng của một sản phẩm
4. Xóa sản phẩm khỏi giỏ hàng
5. Thoát chương trình
==========================================
Mời bạn chọn chức năng (1-5):
"""))
        # [Ghi chú 1]: Xác thực dữ liệu đầu vào của Menu nhằm giới hạn lựa chọn trong khoảng hợp lệ từ 1 đến 5.
        if choice <= 0 or choice > 5:
            print("Chúng tôi chưa có menu này. Vui lòng nhập một lựa chọn khác")

        match choice:
            case 1:
                print('\n-------- CHI TIẾT GIỎ HÀNG --------')
                # [Ghi chú 2]: Thiết kế layout tiêu đề bảng sử dụng toán tử :< để căn lề trái dữ liệu cố định theo từng cột.
                print(f"{'STT':<8} | {'Mã SP':<8} | {'Tên sản phẩm':<30} | {'SL':<10} | {'Thành tiền':<20}")
                print("-" * 85)
                # [Ghi chú 3]: Hàm enumerate() tạo bộ đếm tự động (STT) song song với việc phân rã phần tử trong giỏ hàng.
                for index, (item, name_product, quantity, price) in enumerate(cart_items):
                    # [Ghi chú 4]: Thuật toán tính toán biểu thức Thành tiền bằng tích giữa Số lượng và Đơn giá của sản phẩm.
                    total_price = quantity * price
                    print(f"{index + 1:<8} | {item:<8} | {name_product:<30} | {quantity:<10} | {total_price:<20,}")
                print("-" * 85)
            case 2:
                add_product = input("Nhập mã sản phẩm cần thêm: ")

                # [Ghi chú 5]: Áp dụng kỹ thuật cờ hiệu (Flag) đặt mặc định trạng thái tìm kiếm sản phẩm trùng lặp là False.
                is_exist = False

                for item, name_product, quantity, price in cart_items:
                    if add_product == item:
                        is_exist = True
                        print("Mã sản phẩm đã tồn tại!")
                        break

                # [Ghi chú 6]: Chỉ cho phép nhận thông tin đầu vào và append phần tử mới khi cờ hiệu is_exist không bị thay đổi.
                if not is_exist:
                    add_name = input("Nhập tên sản phẩm cần thêm: ")
                    add_quantity = int(input("Nhập số lượng cần thêm: "))
                    add_price = int(input("Nhập giá sản phẩm: "))
                    cart_items.append([add_product, add_name, add_quantity, add_price])
                    print("Thêm sản phẩm mới vào giỏ hàng thành công!")
            case 3:
                look_change = input("Nhập mã sản phẩm muốn chỉnh sửa: ")
                is_found = False
                for item, name_product, quantity, price in cart_items:
                    if item == look_change:
                        is_found = True
                        # [Ghi chú 7]: Sử dụng phương thức .index() để truy xuất vị trí chính xác của mảng con cần can thiệp dữ liệu.
                        index = cart_items.index([item, name_product, quantity, price])
                        break
                if is_found:
                    number_change = int(input("Nhập số lượng cần thay đổi: "))
                    # [Ghi chú 8]: Truy cập trực tiếp vào chỉ số index đã tìm thấy và ghi đè giá trị mới cho phần tử số lượng (vị trí số 2).
                    cart_items[index][2] = number_change
            case 4:
                delete_product = input("Nhập mã sản phẩm muốn xóa").strip().upper()
                is_found = False
                for item, name_product, quantity, price in cart_items:
                    if item == delete_product:
                        is_found = True
                        index = cart_items.index([item, name_product, quantity, price])
                        break
                if is_found:
                    # [Ghi chú 9]: Sử dụng phương thức .pop() kết hợp vị trí index để xóa hoàn toàn một hàng dữ liệu khỏi mảng tổng.
                    cart_items.pop(index)
                    print("Xóa sản phẩm khỏi giỏ hàng thành công!")
                else:
                    print("Sản phẩm không tồn tại trong giỏ hàng!")
            case 5:
                print("Thoát chương trình")
                break

    except ValueError:
        # [Ghi chú 10]: Ngoại lệ bắt lỗi ValueError ngăn chặn kịch bản người dùng nhập sai kiểu dữ liệu nguyên (Int) gây sập hệ thống.
        print("Vui lòng nhập đúng kiểu dữ liệu!")
