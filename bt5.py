product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20,
        "sold": 5,
        "returned": 1,
        "discount": 0
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 8,
        "sold": 3,
        "returned": 0,
        "discount": 10
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 3,
        "sold": 7,
        "returned": 1,
        "discount": 15
    }
]

# Hàm lấy trạng thái tồn kho
def get_status(quantity):
    if quantity == 0:
        return "Hết hàng"
    elif quantity <= 5:
        return "Sắp hết hàng"
    else:
        return "Còn hàng"

# Hàm tìm sản phẩm theo ID, trả về index hoặc -1
def find_product(product_id):
    for i in range(len(product_list)):
        if product_list[i]["product_id"] == product_id:
            return i
    return -1

while True:
    print("""
===== HỆ THỐNG QUẢN LÝ GIAO DỊCH CỬA HÀNG YODY =====
1. Hiển thị danh sách sản phẩm
2. Bán sản phẩm cho khách hàng
3. Xử lý đổi trả sản phẩm
4. Áp dụng giảm giá cho sản phẩm
5. Nhập thêm hàng vào kho cửa hàng
6. Thoát chương trình
    """)

    choose = input("Mời nhập lựa chọn: ").strip()

    match choose:
        # ==================== CHỨC NĂNG 1 ====================
        case "1":
            if not product_list:
                print("Danh sách sản phẩm hiện đang trống.")
            else:
                print("Danh sách sản phẩm hiện tại:")
                for index, value in enumerate(product_list):
                    status = get_status(value["quantity"])
                    print(f"{index + 1}. Mã SP: {value['product_id']} | Tên: {value['product_name']} | "
                          f"Giá: {value['price']:,} | Tồn kho: {value['quantity']} | "
                          f"Đã bán: {value['sold']} | Đổi trả: {value['returned']} | "
                          f"Giảm giá: {value['discount']}% | Trạng thái: {status}")

        # ==================== CHỨC NĂNG 2 ====================
        case "2":
            find_id = input("Nhập mã sản phẩm khách hàng muốn mua: ").strip().upper()
            i = find_product(find_id)

            if i == -1:
                print("Không tìm thấy sản phẩm !")
            else:
                try:
                    customer_qty = int(input("Nhập số lượng khách mua: "))
                    if customer_qty <= 0:
                        print("Số lượng mua phải là số nguyên dương !")
                    elif customer_qty > product_list[i]["quantity"]:
                        print(f"Số lượng tồn kho không đủ! Hiện còn: {product_list[i]['quantity']}")
                    else:
                        price_sold = product_list[i]["price"] * (100 - product_list[i]["discount"]) / 100
                        total = price_sold * customer_qty
                        product_list[i]["quantity"] -= customer_qty  # ✅ trừ tồn kho
                        product_list[i]["sold"] += customer_qty      # ✅ tăng đã bán
                        print(f"Bán thành công!")
                        print(f"Tổng tiền khách cần thanh toán: {total:,.0f} VNĐ")
                except ValueError:
                    print("Số lượng không hợp lệ, vui lòng nhập số nguyên !")

        # ==================== CHỨC NĂNG 3 ====================
        case "3":
            find_id = input("Nhập mã sản phẩm khách muốn đổi/trả: ").strip().upper()
            i = find_product(find_id)

            if i == -1:
                print("Không tìm thấy sản phẩm !")
            else:
                try:
                    return_qty = int(input("Nhập số lượng đổi/trả: "))
                    if return_qty <= 0:
                        print("Số lượng phải là số nguyên dương !")
                    elif return_qty > product_list[i]["sold"]:
                        print(f"Số lượng đổi/trả vượt quá số đã bán! Đã bán: {product_list[i]['sold']}")
                    else:
                        price_refund = product_list[i]["price"] * (100 - product_list[i]["discount"]) / 100
                        total_refund = price_refund * return_qty
                        product_list[i]["sold"] -= return_qty      # ✅ giảm đã bán
                        product_list[i]["quantity"] += return_qty  # ✅ tăng tồn kho
                        product_list[i]["returned"] += return_qty  # ✅ tăng đổi trả
                        print(f"Đổi/trả thành công!")
                        print(f"Số tiền hoàn lại cho khách: {total_refund:,.0f} VNĐ")
                except ValueError:
                    print("Số lượng không hợp lệ, vui lòng nhập số nguyên !")

        # ==================== CHỨC NĂNG 4 ====================
        case "4":
            find_id = input("Nhập mã sản phẩm cần áp dụng giảm giá: ").strip().upper()
            i = find_product(find_id)

            if i == -1:
                print("Không tìm thấy sản phẩm !")
            else:
                try:
                    discount = int(input("Nhập phần trăm giảm giá (0 - 70): "))
                    if discount < 0 or discount > 70:
                        print("Phần trăm giảm giá phải từ 0 đến 70 !")
                    else:
                        product_list[i]["discount"] = discount
                        print(f"Áp dụng giảm giá {discount}% cho {product_list[i]['product_name']} thành công!")
                except ValueError:
                    print("Phần trăm không hợp lệ, vui lòng nhập số nguyên !")

        # ==================== CHỨC NĂNG 5 ====================
        case "5":
            find_id = input("Nhập mã sản phẩm cần nhập thêm: ").strip().upper()
            i = find_product(find_id)

            if i == -1:
                print("Không tìm thấy sản phẩm !")
            else:
                try:
                    add_qty = int(input("Nhập số lượng nhập thêm: "))
                    if add_qty <= 0:
                        print("Số lượng phải là số nguyên dương !")
                    else:
                        product_list[i]["quantity"] += add_qty
                        print(f"Nhập thêm {add_qty} sản phẩm thành công! "
                              f"Tồn kho hiện tại: {product_list[i]['quantity']}")
                except ValueError:
                    print("Số lượng không hợp lệ, vui lòng nhập số nguyên !")

        # ==================== CHỨC NĂNG 6 ====================
        case "6":
            print("Thoát chương trình.")
            break

        case _:
            print("Lựa chọn không hợp lệ, mời nhập lại !")