# (1) Phân tích và thiết kế
# a) Biến Global
# inventory_stock = 100
# total_revenue = 0.0
# inventory_stock:
# Lưu số lượng tồn kho hiện tại.
# Được thay đổi trong add_stock() và process_sale().
# total_revenue:
# Lưu tổng doanh thu cửa hàng.
# Được cập nhật trong process_sale().
# => Đây là Global Variables vì được khai báo ngoài hàm và nhiều hàm cùng sử dụng.

# b) Biến Local
# Ví dụ trong:
# discount
# subtotal
# vat
# final_total

# Các biến này chỉ tồn tại bên trong: calculate_final_price()
# => Là Local Variables.

# (Số lượng sản phẩm trong kho ban đầu) 
inventory_stock = 100 

# (Tổng doanh thu ban đầu)
total_revenue = 0.0 


def add_stock(amount):
    '''
    Thêm sô lượng vào biến toàn cục inventory

    Parameters:
        amount (int): Số hàng cần thêm.

    Returns:
        None    
    '''
    global inventory_stock
    inventory_stock+=amount

    print(f'Đã nhập thành công {amount} sản phẩm.')
    print(f'Tồn kho hiện tại: {inventory_stock}')


def calculate_final_price(quantity, price):
    """
    Calculate final payment including discount and VAT.

    Parameters:
        quantity (int): Number of products.
        price (float): Price per product.

    Returns:
        float: Final payment amount.
    """

    subtotal = quantity * price

    discount = 0

    if subtotal >= 1000:
        discount = subtotal * 0.1

    total_after_discount = subtotal - discount

    vat = total_after_discount * 0.08

    final_total = total_after_discount + vat

    print("-> Hóa đơn chi tiết:")
    print(f"Số lượng: {quantity} | Đơn giá: ${price}")
    print(f"Tạm tính: ${subtotal}")
    print(f"Giảm giá (10%): ${discount}")
    print(f"Thuế VAT (8%): ${vat}")
    print(f"Tổng thanh toán: ${final_total}")

    return final_total



def process_sale(quantity, final_total):
    global inventory_stock
    global total_revenue

    if quantity > inventory_stock:
        print(f"Lỗi: Không đủ hàng trong kho. Tồn kho hiện tại chỉ còn {inventory_stock}.")

        return

    inventory_stock -= quantity

    total_revenue += final_total

    print("Đã bán thành công!")


def print_report():
    print("\n--- BÁO CÁO KINH DOANH ---")
    print(f"Tồn kho hiện tại: {inventory_stock} sản phẩm")
    print(f"Tổng doanh thu: ${total_revenue}")
    print("---------------------------")


def main():
    while True:
        try:
            choice = int(input('''\n========== TECHSTORE MANAGEMENT SYSTEM ==========
1. Nhập thêm hàng vào kho
2. Bán hàng (Tính toán hóa đơn)
3. Xem báo cáo tổng quan
4. Thoát chương trình
=================================================
Chọn chức năng (1-4): '''))
            print()
            match choice:
                case 1:
                    print('\n-- Nhập hàng --')

                    try:
                        amount = int(input('Nhập số lượng sản phẩm muốn thêm: '))

                        if amount <= 0:
                            print('Số lượng phải lớn hơn 0')
                            continue

                        add_stock(amount)
                    except ValueError:
                        print('Nhập không hợp lệ, vui lòng nhập số nguyên.')

                case "2":
                    print("\n--- BÁN HÀNG ---")
                    try:
                        quantity = int(input("Nhập số lượng mua: "))

                        price = float(input("Nhập đơn giá ($): "))

                        if quantity <= 0 or price <= 0:
                            print("Dữ liệu nhập vào phải lớn hơn 0.")
                            continue

                        final_total = calculate_final_price(quantity, price)

                        process_sale(quantity, final_total)

                    except ValueError:
                        print("Vui lòng nhập dữ liệu số hợp lệ.")

                case 3:
                    print_report()

                case 4:
                    print('Thoát chương trình.')
                    break

                case _:
                    print('Chức năng không hợp lệ.')

        except ValueError:
            print('Không hợp lệ, vui lòng nhập số (1-4).')

main()