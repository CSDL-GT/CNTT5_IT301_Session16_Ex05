# Phân tích và thiết kế: xếp sản phẩm Điện Máy Xanh

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem theo giá | Lựa chọn thuật toán 1-3 (chuỗi) | Mỗi dòng `mã \| tên \| giá nghìn`, rồi `Số phép so sánh: k` | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 3.` |
| 2. Thêm sản phẩm | Mã, tên, giá (đều là chuỗi) | `Đã thêm <mã>` (mã viết hoa) | `Lỗi: Mã phải có dạng DMX và 3 chữ số`; `Lỗi: Mã đã có: <mã>`; `Lỗi: Tên sản phẩm không được để trống`; `Lỗi: Giá phải là số nguyên từ 10 đến 100000` |
| 3. Đo thời gian | Không nhập (n = 500, 1000, 2000) | Bảng `n \| selection (ms) \| bubble (ms) \| insertion (ms)` | Không có |
| 4. Thoát | Không nhập | `Tạm biệt!`, kết thúc chương trình | Không có |

Menu chính nhập sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` (đề không quy định, tự chọn theo mẫu của menu phụ).

### Các bẫy

| Bẫy | Đầu vào | Kết quả mong đợi |
|---|---|---|
| 1. Cùng giá | DMX101 và DMX102 cùng 690 | DMX101 đứng trước ở cả ba thuật toán (so cặp `(giá, mã)`) |
| 2. Đếm đúng | 100 sản phẩm đã xếp / xếp ngược | Selection, bubble, insertion: 4950 / 99 / 99 và 4950 / 4950 / 4950 |
| 3. Dữ liệu sai | Mã sai dạng, mã trùng, giá ngoài khoảng, số thập phân, tên trống | Báo đúng lỗi, danh sách không đổi |
| 4. Đo đúng | Bảng đo | Dựng dữ liệu trước khi bấm giờ; mỗi thuật toán xếp một bản chép |
| 5. Danh sách gốc | Gọi `sort_products` | Trả list mới, list gốc giữ nguyên; không dùng `sort()`, `sorted()` |

## 2. Luồng chương trình (cả menu phụ)

```
products = make_products()
lặp:
    in menu chính, đọc lựa chọn
    nếu "1":
        in menu phụ, đọc lựa chọn
        nếu không thuộc {1, 2, 3}: báo lỗi, quay lại menu chính
        (result, count) = sort_products(products, thuật toán)
        in result và count
    nếu "2":
        đọc mã, tên, giá
        thử add_product(...): in "Đã thêm <mã>"
        nếu ValueError: in "Lỗi: <thông báo>"
    nếu "3": rows = bench([500, 1000, 2000]); in bảng
    nếu "4": chào, thoát
    khác: báo lựa chọn không hợp lệ
(hết dữ liệu nhập hoặc Ctrl+C: chào, thoát)
```

`add_product`: chuẩn hóa mã (bỏ khoảng trắng, viết hoa) → kiểm tra dạng mã → mã trùng → tên → giá → chỉ khi tất cả đúng mới thêm.

## 3. Chạy tay ba thuật toán trên 5 sản phẩm

Đầu vào (viết tắt `mã(giá)`): 104(1290), 101(690), 107(890), 102(690), 110(2190)

### Selection sort: 10 phép so sánh

| Lượt | Số phép so | Phần tử nhỏ nhất | Danh sách sau lượt |
|---|---|---|---|
| 1 | 4 | 101 | 101, 104, 107, 102, 110 |
| 2 | 3 | 102 | 101, 102, 107, 104, 110 |
| 3 | 2 | 107 | 101, 102, 107, 104, 110 |
| 4 | 1 | 104 | 101, 102, 107, 104, 110 |

Tổng: 4 + 3 + 2 + 1 = **10**

### Bubble sort (dừng sớm): 9 phép so sánh

| Lượt | Số phép so | Có đổi chỗ | Danh sách sau lượt |
|---|---|---|---|
| 1 | 4 | Có | 101, 107, 102, 104, 110 |
| 2 | 3 | Có | 101, 102, 107, 104, 110 |
| 3 | 2 | Không, dừng | 101, 102, 107, 104, 110 |

Tổng: 4 + 3 + 2 = **9**

### Insertion sort: 7 phép so sánh

| Chèn | Các phép so | Số phép so | Danh sách sau khi chèn |
|---|---|---|---|
| 101 | với 104 (dịch) | 1 | 101, 104, 107, 102, 110 |
| 107 | với 104 (dịch), 101 (dừng) | 2 | 101, 107, 104, 102, 110 |
| 102 | với 104 (dịch), 107 (dịch), 101 (dừng) | 3 | 101, 102, 107, 104, 110 |
| 110 | với 104 (dừng) | 1 | 101, 102, 107, 104, 110 |

Tổng: 1 + 2 + 3 + 1 = **7**

## 4. Bảng số đo trên máy của bạn

Trung vị của 5 lần chạy:

| n | selection (ms) | bubble (ms) | insertion (ms) |
|---|---|---|---|
| 500 | 16.9 | 21.2 | 9.8 |
| 1000 | 67.3 | 84.4 | 41.6 |
| 2000 | 269.4 | 365.8 | 181.7 |

Phiên bản Python, máy đo: Python 3.13.18, máy ảo Linux, Intel Xeon 2.10 GHz, 2 CPU.

## 5. Nhận xét

**Khi n gấp đôi, thời gian tăng bao nhiêu lần?**

| n | selection | bubble | insertion |
|---|---|---|---|
| 500 → 1000 | 3.98 | 3.98 | 4.24 |
| 1000 → 2000 | 4.00 | 4.33 | 4.37 |

Cả ba tăng khoảng 4 lần. Lý do: cả ba có độ phức tạp O(n²) trên dữ liệu ngẫu nhiên, nên n gấp 2 thì khối lượng việc gấp khoảng 2² = 4. Ví dụ selection sort luôn so n(n-1)/2 lần: 124750, 499500, 1999000.

Insertion sort nhanh nhất vì trên dữ liệu ngẫu nhiên nó chỉ so khoảng n²/4 lần, bằng một nửa selection sort. Bubble sort chậm nhất vì số phép so gần bằng selection nhưng phải đổi chỗ nhiều hơn hẳn.

**Vì sao số phép so sánh là thước đo tốt hơn thời gian?**

- Cùng một đầu vào và cùng một cách cài đặt thì số phép so luôn như nhau, trên mọi máy.
- Thời gian phụ thuộc CPU, phiên bản Python, chương trình khác đang chạy. Trong 5 lần đo ở trên, có lần insertion với n = 2000 mất 281.2 ms, các lần khác chỉ 175-186 ms.
- Số phép so cho thấy trực tiếp thuật toán tăng theo n như thế nào.

Hạn chế: số phép so không tính chi phí đổi chỗ hay dịch phần tử, nên hai thuật toán có số phép so gần nhau vẫn có thể chạy nhanh chậm khác nhau (selection và bubble). Vì vậy nên xem cả hai số đo.

**Đề xuất:** dùng insertion sort cho nút "Giá thấp đến cao": nhanh nhất trong phép đo, và chỉ cần n-1 phép so khi danh sách đã xếp sẵn. Nếu danh mục rất lớn thì cả ba đều không phù hợp, nên dùng thuật toán O(n log n).
