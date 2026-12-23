"""Chương trình menu dòng lệnh xếp sản phẩm Điện Máy Xanh. Chạy: python main.py"""
from xep_san_pham import make_products, add_product, sort_products, bench, ALGORITHMS


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== ĐIỆN MÁY XANH - XẾP SẢN PHẨM THEO GIÁ =====")
    print("1. Xem sản phẩm theo giá")
    print("2. Thêm sản phẩm")
    print("3. Đo thời gian ba thuật toán")
    print("4. Thoát")


def view_products(products):
    """Chức năng 1: chọn thuật toán, in danh sách đã xếp và số phép so sánh."""
    print("1. Selection sort")
    print("2. Bubble sort")
    print("3. Insertion sort")
    choice = input("Chọn thuật toán (1-3): ").strip()
    if choice not in ("1", "2", "3"):
        print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 3.")
        return
    result, count = sort_products(products, ALGORITHMS[int(choice) - 1])
    for code, name, price in result:
        print(f"{code} | {name} | {price} nghìn")
    print(f"Số phép so sánh: {count}")


def input_product(products):
    """Chức năng 2: nhập và thêm một sản phẩm."""
    code = input("Mã sản phẩm: ")
    name = input("Tên sản phẩm: ")
    price_text = input("Giá (nghìn đồng): ")
    try:
        print(f"Đã thêm {add_product(products, code, name, price_text)}")
    except ValueError as error:
        print(f"Lỗi: {error}")


def show_bench():
    """Chức năng 3: in bảng thời gian chạy của ba thuật toán."""
    print("n | selection (ms) | bubble (ms) | insertion (ms)")
    for n, selection_ms, bubble_ms, insertion_ms in bench([500, 1000, 2000]):
        print(f"{n} | {selection_ms:.1f} | {bubble_ms:.1f} | {insertion_ms:.1f}")


def main():
    """Vòng lặp menu; chức năng 1 có menu phụ chọn thuật toán; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    products = make_products()
    try:
        while True:
            show_menu()
            choice = input("Chọn chức năng (1-4): ").strip()
            if choice == "1":
                view_products(products)
            elif choice == "2":
                input_product(products)
            elif choice == "3":
                show_bench()
            elif choice == "4":
                print("Tạm biệt!")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")
    except (EOFError, KeyboardInterrupt):
        # Hết dữ liệu nhập hoặc bấm Ctrl+C: thoát êm, không in traceback
        print("\nTạm biệt!")


if __name__ == "__main__":
    main()
