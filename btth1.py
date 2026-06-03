cart_items = [
    ["P001", "Dien thoai iPhone 15", 1, 25000000],
    ["P002", "Op lung Silicon", 2, 150000]
]

while True:
    print("\n===== SHOPEE CART MANAGEMENT CLI =====")
    print("1. Xem chi tiết giỏ hàng và tổng tiền")
    print("2. Thêm sản phẩm mới hoặc tăng số lượng")
    print("3. Cập nhật số lượng sản phẩm")
    print("4. Xóa sản phẩm khỏi giỏ hàng")
    print("5. Thoát chương trình")

    choice = input("Nhập lựa chọn của bạn (1-5): ")

    if choice == "1":
        if len(cart_items) == 0:
            print("Giỏ hàng hiện đang trống.")
        else:
            total_quantity = 0
            total_price = 0

            print("\nCHI TIẾT GIỎ HÀNG")
            print(f"{'Mã SP':<10}{'Tên sản phẩm':<30}{'Số lượng':<12}{'Đơn giá':<15}{'Thành tiền'}")
            print("-" * 85)

            for item in cart_items:
                product_id = item[0]
                product_name = item[1]
                quantity = item[2]
                price = item[3]
                amount = quantity * price

                total_quantity += quantity
                total_price += amount

                print(f"{product_id:<10}{product_name:<30}{quantity:<12}{price:<15,}{amount:,}")

            print("-" * 85)
            print(f"Tổng số lượng sản phẩm: {total_quantity}")
            print(f"Tổng tiền giỏ hàng: {total_price:,} VNĐ")

    elif choice == "2":
        product_id = input("Nhập mã sản phẩm: ").strip().upper()
        product_name = input("Nhập tên sản phẩm: ")

        quantity = int(input("Nhập số lượng: "))
        price = int(input("Nhập đơn giá: "))

        if quantity <= 0 or price < 0:
            print("[Lỗi] Số lượng phải lớn hơn 0 và đơn giá không được âm.")
        else:
            found = False

            for item in cart_items:
                if item[0] == product_id:
                    item[2] += quantity
                    found = True
                    print("Sản phẩm đã tồn tại, đã tăng số lượng.")
                    break

            if found == False:
                cart_items.append([product_id, product_name, quantity, price])
                print("Thêm sản phẩm mới thành công.")

    elif choice == "3":
        product_id = input("Nhập mã sản phẩm cần cập nhật: ").strip().upper()
        new_quantity = int(input("Nhập số lượng mới: "))

        if new_quantity <= 0:
            print("[Lỗi] Số lượng mới phải lớn hơn 0.")
        else:
            found = False

            for item in cart_items:
                if item[0] == product_id:
                    item[2] = new_quantity
                    found = True
                    print("Cập nhật số lượng thành công.")
                    break

            if found == False:
                print("Mã sản phẩm không tồn tại trong giỏ hàng.")

    elif choice == "4":
        product_id = input("Nhập mã sản phẩm cần xóa: ").strip().upper()
        found = False

        for item in cart_items:
            if item[0] == product_id:
                cart_items.remove(item)
                found = True
                print("Xóa sản phẩm khỏi giỏ hàng thành công.")
                break

        if found == False:
            print("Mã sản phẩm không tồn tại trong giỏ hàng.")

    elif choice == "5":
        print("Thoát chương trình.")
        break

    else:
        print("[Lỗi] Lựa chọn không hợp lệ, vui lòng nhập lại số từ 1 đến 5!")