# Input: 
# Lựa chọn menu (từ '1'-'5')
# Mã sản phẩm (String)
# Tên sản phẩm (String) 
# Giá bán và Số lượng (chuỗi String toàn số, sau đó ép về Integer > 0).

# Output: 
# Hiển thị danh sách sản phẩm 
# Thông báo thêm/sửa/xóa thành công
# Các cảnh báo lỗi khi nhập sai định dạng hoặc mã sản phẩm không hợp lệ.

# Giải pháp
# Bẫy 1: Dùng .strip().upper() để xóa khoảng trắng thừa và viết hoa
# Bẫy 2 & 3: Dùng vòng lặp for duyệt product_list. Nếu p["product_id"] == id_nhap_vao, 
# bật cờ is_duplicate = True hoặc gán đối tượng vào biến tạm product_to_update 
# Bẫy 4: Dùng vòng lặp while True, kết hợp hàm .isdigit() để kiểm tra chuỗi có chứa ký tự chữ cái hay không
# Nếu đúng mới dùng int() và kiểm tra điều kiện $> 0$
# Bẫy 5: Dùng case _: trong cấu trúc match...case để bắt các giá trị ngoài 1-5.

product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 15
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 10
    }
]

while True:
    print("===== HỆ THỐNG QUẢN LÝ SẢN PHẨM YODY =====")
    print("1. Hiển thị danh sách sản phẩm")
    print("2. Thêm sản phẩm mới")
    print("3. Cập nhật thông tin sản phẩm")
    print("4. Xóa sản phẩm theo mã")
    print("5. Thoát chương trình")
    choice = input("Vui lòng chọn chức năng (1-5): ").strip()

    match choice:
        case '1':
            if not product_list:
                print("Danh sách sản phẩm hiện đang trống.")
            else:
                print("Danh sách sản phẩm hiện tại:")
                for index, p in enumerate(product_list, start=1):
                    print(f"{index}. Mã SP: {p['product_id']} | Tên: {p['product_name']} | Giá: {p['price']} | Số lượng: {p['quantity']}")
                    
        case '2':
            print("--- Thêm sản phẩm mới ---")
            new_id = input("Nhập mã sản phẩm: ").strip().upper()
            
            is_duplicate = False
            for p in product_list:
                if p["product_id"] == new_id:
                    is_duplicate = True
                    break
                    
            if is_duplicate:
                print("Mã sản phẩm bị trùng!")
            else:
                new_name = input("Nhập tên sản phẩm: ").strip()
                
                while True:
                    price_input = input("Nhập giá sản phẩm: ").strip()
                    if price_input.isdigit(): 
                        new_price = int(price_input)
                        if new_price > 0:
                            break
                        else:
                            print("Giá không hợp lệ (Phải lớn hơn 0). Vui lòng nhập lại!")
                    else:
                        print("Giá không hợp lệ (Phải là số). Vui lòng nhập lại!")
                while True:
                    quantity_input = input("Nhập số lượng sản phẩm: ").strip()
                    if quantity_input.isdigit():
                        new_quantity = int(quantity_input)
                        if new_quantity > 0:
                            break
                        else:
                            print("Số lượng không hợp lệ (Phải lớn hơn 0). Vui lòng nhập lại!")
                    else:
                        print("Số lượng không hợp lệ (Phải là số). Vui lòng nhập lại!")
                
                new_product = {
                    "product_id": new_id,
                    "product_name": new_name,
                    "price": new_price,
                    "quantity": new_quantity
                }
                product_list.append(new_product)
                print("Thêm sản phẩm thành công!")
                
        case '3':
            print("--- Cập nhật thông tin sản phẩm ---")
            update_id = input("Nhập mã sản phẩm cần cập nhật: ").strip().upper()
            
            product_to_update = None
            for p in product_list:
                if p["product_id"] == update_id:
                    product_to_update = p
                    break
            
            if not product_to_update:
                print("Không tìm thấy mã sản phẩm cần cập nhật!")
            else:
                new_name = input("Nhập tên sản phẩm mới: ").strip()
                
                while True:
                    price_input = input("Nhập giá sản phẩm mới: ").strip()
                    if price_input.isdigit():
                        new_price = int(price_input)
                        if new_price > 0:
                            break
                        else:
                            print("Giá không hợp lệ (Phải lớn hơn 0). Vui lòng nhập lại!")
                    else:
                        print("Giá không hợp lệ (Phải là số). Vui lòng nhập lại!")
                
                while True:
                    quantity_input = input("Nhập số lượng sản phẩm mới: ").strip()
                    if quantity_input.isdigit():
                        new_quantity = int(quantity_input)
                        if new_quantity > 0:
                            break
                        else:
                            print("Số lượng không hợp lệ (Phải lớn hơn 0). Vui lòng nhập lại!")
                    else:
                        print("Số lượng không hợp lệ (Phải là số). Vui lòng nhập lại!")
                
                product_to_update["product_name"] = new_name
                product_to_update["price"] = new_price
                product_to_update["quantity"] = new_quantity
                print("Cập nhật sản phẩm thành công!")
                
        case '4':
            print("--- Xóa sản phẩm ---")
            delete_id = input("Nhập mã sản phẩm cần xóa: ").strip().upper()
            
            product_to_delete = None
            for p in product_list:
                if p["product_id"] == delete_id:
                    product_to_delete = p
                    break
            
            if not product_to_delete:
                print("Không tìm thấy mã sản phẩm cần xoá!")
            else:
                product_list.remove(product_to_delete)
                print("Xóa sản phẩm thành công!")
                
        case '5':
            print("Thoát chương trình.")
            break
            
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")