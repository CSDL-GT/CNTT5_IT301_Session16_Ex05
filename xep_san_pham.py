"""Xếp sản phẩm theo giá ở Điện Máy Xanh bằng ba thuật toán, đếm phép so sánh và đo thời gian."""
import random
import timeit

ALGORITHMS = ["selection", "bubble", "insertion"]

DIGITS = "0123456789"  # chỉ nhận chữ số thường, không dùng isdigit() vì nhận cả "²"
MIN_PRICE = 10
MAX_PRICE = 100000


def make_products():
    """Có sẵn. Dữ liệu mẫu: list [mã, tên, giá (nghìn đồng)] theo thứ tự nhập."""
    return [["DMX104", "Nồi cơm điện", 1290], ["DMX101", "Quạt đứng", 690], ["DMX107", "Máy xay sinh tố", 890],
            ["DMX102", "Bàn ủi hơi nước", 690], ["DMX110", "Lò vi sóng", 2190]]


def _is_digits(text):
    """True nếu text khác rỗng và chỉ gồm các chữ số 0-9."""
    return text != "" and all(char in DIGITS for char in text)


def add_product(products, code, name, price_text):
    """Thêm sản phẩm; mã DMX + 3 chữ số, không trùng; giá nguyên từ 10 đến 100000; trả mã."""
    # Kiểm tra hết rồi mới thêm, nên khi có lỗi danh sách không đổi
    code = code.strip().upper()
    if len(code) != 6 or not code.startswith("DMX") or not _is_digits(code[3:]):
        raise ValueError("Mã phải có dạng DMX và 3 chữ số")
    for product in products:
        if product[0] == code:
            raise ValueError(f"Mã đã có: {code}")

    name = name.strip()
    if name == "":
        raise ValueError("Tên sản phẩm không được để trống")

    price_text = price_text.strip()
    price_error = "Giá phải là số nguyên từ 10 đến 100000"
    # Chặn chuỗi quá dài trước khi gọi int()
    if not _is_digits(price_text) or len(price_text.lstrip("0")) > len(str(MAX_PRICE)):
        raise ValueError(price_error)
    price = int(price_text)
    if price < MIN_PRICE or price > MAX_PRICE:
        raise ValueError(price_error)

    products.append([code, name, price])
    return code


def _comes_before(first, second):
    """True nếu first đứng trước second: giá nhỏ hơn, cùng giá thì mã nhỏ hơn."""
    return (first[2], first[0]) < (second[2], second[0])


def _selection_sort(items):
    """Xếp tại chỗ bằng selection sort, trả số phép so sánh."""
    count = 0
    for i in range(len(items) - 1):
        min_index = i
        for j in range(i + 1, len(items)):
            count += 1
            if _comes_before(items[j], items[min_index]):
                min_index = j
        items[i], items[min_index] = items[min_index], items[i]
    return count


def _bubble_sort(items):
    """Xếp tại chỗ bằng bubble sort có cờ dừng sớm, trả số phép so sánh."""
    count = 0
    for end in range(len(items) - 1, 0, -1):
        swapped = False
        for j in range(end):
            count += 1
            if _comes_before(items[j + 1], items[j]):
                items[j], items[j + 1] = items[j + 1], items[j]
                swapped = True
        if not swapped:  # cả lượt không đổi chỗ: danh sách đã xếp xong
            break
    return count


def _insertion_sort(items):
    """Xếp tại chỗ bằng insertion sort, trả số phép so sánh."""
    count = 0
    for i in range(1, len(items)):
        current = items[i]
        j = i - 1
        while j >= 0:
            count += 1  # tính cả lần so làm vòng lặp dừng
            if not _comes_before(current, items[j]):
                break
            items[j + 1] = items[j]
            j -= 1
        items[j + 1] = current
    return count


def sort_products(products, algorithm):
    """(list MỚI xếp giá tăng dần, số phép so sánh hai sản phẩm) theo thuật toán đã chọn; không sửa products."""
    sorters = {"selection": _selection_sort, "bubble": _bubble_sort, "insertion": _insertion_sort}
    if algorithm not in sorters:
        raise ValueError("Thuật toán phải là selection, bubble hoặc insertion")
    result = products[:]  # bản chép, danh sách gốc giữ nguyên
    count = sorters[algorithm](result)
    return result, count


def bench(sizes):
    """Mỗi n trong sizes một dòng (n, ms selection, ms bubble, ms insertion): xếp n sản phẩm ngẫu nhiên (hạt giống 5), mỗi cách 1 lần."""
    rows = []
    for n in sizes:
        # Dựng dữ liệu trước khi bấm giờ. Mã chỉ dùng để đo nên có thể dài hơn 3 chữ số
        rng = random.Random(5)
        data = [[f"DMX{i:03d}", f"Sản phẩm {i}", rng.randint(MIN_PRICE, MAX_PRICE)] for i in range(n)]
        row = [n]
        for algorithm in ALGORITHMS:
            # sort_products tự chép data nên ba thuật toán nhận cùng đầu vào
            seconds = timeit.timeit(lambda: sort_products(data, algorithm), number=1)
            row.append(seconds * 1000)
        rows.append(tuple(row))
    return rows
