inventory_stock = 100
total_revenue = 0.0


def add_stock():
    global inventory_stock

    amount = input("Nhập số lượng sản phẩm muốn thêm: ")

    if not amount.isdigit():
        print("Dữ liệu nhập vào phải lớn hơn 0.")
        return

    amount = int(amount)

    if amount <= 0:
        print("Dữ liệu nhập vào phải lớn hơn 0.")
        return

    inventory_stock += amount

    print(f"Đã nhập thành công {amount} sản phẩm.")
    print(f"Tồn kho hiện tại: {inventory_stock}")


def process_sale(quantity):
    global inventory_stock

    if quantity > inventory_stock:
        print(
            f"Lỗi: Không đủ hàng trong kho. Tồn kho hiện tại chỉ còn {inventory_stock}."
        )
        return False

    return True


def calculate_final_price(quantity, price):
    """
    Tính tổng tiền sau giảm giá và VAT.
    Trả về tổng thanh toán cuối cùng.
    """

    subtotal = quantity * price

    discount = 0
    if subtotal >= 1000:
        discount = subtotal * 0.1

    after_discount = subtotal - discount
    vat = after_discount * 0.08
    final_total = after_discount + vat

    print("-> Hóa đơn chi tiết:")
    print(f"Số lượng: {quantity} | Đơn giá: ${price}")
    print(f"Tạm tính: ${subtotal}")
    print(f"Giảm giá (10%): ${discount}")
    print(f"Thuế VAT (8%): ${vat}")
    print(f"Tổng thanh toán: ${final_total}")

    return final_total


def sell_product():
    global inventory_stock
    global total_revenue

    quantity = input("Nhập số lượng mua: ")
    price = input("Nhập đơn giá ($): ")

    if not quantity.isdigit():
        print("Dữ liệu nhập vào phải lớn hơn 0.")
        return

    quantity = int(quantity)

    if quantity <= 0:
        print("Dữ liệu nhập vào phải lớn hơn 0.")
        return

    try:
        price = float(price)
    except:
        print("Dữ liệu nhập vào phải lớn hơn 0.")
        return

    if price <= 0:
        print("Dữ liệu nhập vào phải lớn hơn 0.")
        return

    if not process_sale(quantity):
        return

    final_total = calculate_final_price(quantity, price)

    inventory_stock -= quantity
    total_revenue += final_total

    print("Đã bán thành công!")


def print_report():
    """
    Hiển thị báo cáo tồn kho và doanh thu hiện tại.
    """

    print("--- BÁO CÁO KINH DOANH ---")
    print(f"Tồn kho hiện tại: {inventory_stock} sản phẩm")
    print(f"Tổng doanh thu: ${total_revenue}")


def main():
    while True:
        choice = input("""
========== TECHSTORE MANAGEMENT SYSTEM ==========
1. Nhập thêm hàng vào kho
2. Bán hàng
3. Xem báo cáo tổng quan
4. Thoát chương trình
=================================================
Chọn chức năng (1-4):
""")

        match choice:
            case "1":
                add_stock()

            case "2":
                sell_product()

            case "3":
                print_report()

            case "4":
                print("Thoát chương trình!")
                break

            case _:
                print("Lựa chọn không hợp lệ.")


main()