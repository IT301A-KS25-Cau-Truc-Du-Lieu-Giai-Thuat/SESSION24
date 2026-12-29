# Phân tích và thiết kế: hệ thống ghép phụ kiện FPT Shop

## 1. Input / Output

| Chức năng | Đầu vào | Kết quả trả về / hiển thị | Trường hợp lỗi |
|---|---|---|---|
| `make_catalog()` | Không có | Danh sách phụ kiện mẫu, mỗi phần tử gồm giá, mã, tên | Không có |
| `show_accessories()` | Danh sách phụ kiện | Hiển thị danh sách theo số thứ tự, mã, tên và giá | Không có |
| `check_amount()` | Số tiền dạng chuỗi hoặc số nguyên | Trả về số tiền kiểu `int` | Báo lỗi nếu số tiền không hợp lệ |
| `exact_pair()` | Danh sách phụ kiện đã sắp xếp và ngân sách | Trả về hai phụ kiện có tổng giá đúng ngân sách và số bước | Trả về `None` nếu không tìm được |
| `closest_pair()` | Danh sách phụ kiện đã sắp xếp và ngân sách | Trả về hai phụ kiện có tổng giá lớn nhất nhưng không vượt ngân sách | Trả về `None` nếu không đủ mua hai món |
| `add_item()` | Danh sách phụ kiện, tập mã `set`, giá, mã và tên | Thêm phụ kiện đúng vị trí, trả về phụ kiện và vị trí | Báo lỗi nếu giá, mã, tên không hợp lệ hoặc mã bị trùng |
| `label()` | Một cặp phụ kiện | Trả về chuỗi mô tả hai phụ kiện | Không có |

## 2. Luồng chương trình

1. Tạo danh sách phụ kiện ban đầu bằng `make_catalog()`.
2. Hiển thị menu gồm các chức năng:
   - Xem danh sách phụ kiện.
   - Tìm hai phụ kiện có tổng giá đúng ngân sách.
   - Tìm hai phụ kiện gần ngân sách nhất nhưng không vượt ngân sách.
   - Thêm phụ kiện mới.
   - Thoát chương trình.
3. Khi người dùng chọn chức năng, `main()` nhận dữ liệu bằng `input()`.
4. Gọi hàm nghiệp vụ tương ứng để xử lý.
5. Dùng `try/except` để bắt lỗi và hiển thị thông báo.
6. Khi thoát, hiển thị tổng số phụ kiện hiện có.

## 3. Thuật toán tìm hai phụ kiện bằng hai con trỏ

Danh sách được sắp xếp tăng dần theo `(giá, mã)`.

- `lo`: trỏ vào phụ kiện có giá thấp ở đầu danh sách.
- `hi`: trỏ vào phụ kiện có giá cao ở cuối danh sách.
- Tính tổng giá của hai phụ kiện đang xét.

Quy tắc di chuyển:

| Điều kiện | Cách xử lý |
|---|---|
| Tổng giá bằng ngân sách | Trả về cặp phụ kiện |
| Tổng giá nhỏ hơn ngân sách | Tăng `lo` để chọn phụ kiện đắt hơn |
| Tổng giá lớn hơn ngân sách | Giảm `hi` để chọn phụ kiện rẻ hơn |

Mỗi lần tính tổng được tính là một bước. Vòng lặp dừng khi `lo >= hi`, đảm bảo không ghép một phụ kiện với chính nó.

Độ phức tạp: `O(n)` thời gian và `O(1)` bộ nhớ phụ trợ.

## 4. Thuật toán tìm cặp gần ngân sách nhất

Sử dụng hai con trỏ tương tự hàm `exact_pair()`.

- Nếu tổng giá không vượt ngân sách, lưu lại cặp nếu tổng giá lớn hơn kết quả tốt nhất trước đó, sau đó tăng `lo`.
- Nếu tổng giá vượt ngân sách, giảm `hi`.
- Sau khi vòng lặp kết thúc, trả về cặp có tổng giá lớn nhất nhưng không vượt ngân sách.

Nếu không có cặp nào phù hợp thì trả về `None`.

Độ phức tạp: `O(n)` thời gian và `O(1)` bộ nhớ phụ trợ.

## 5. Sử dụng set để kiểm tra mã phụ kiện

Tạo tập mã từ danh sách ban đầu:

```python
codes = {code for price, code, name in catalog}
```

Sử dụng `set` giúp kiểm tra mã đã tồn tại bằng:

```python
if code in codes:
    raise ValueError(...)
```

Khi thêm phụ kiện thành công, cập nhật tập mã:

```python
codes.add(code)
```

Trung bình, thao tác kiểm tra và thêm phần tử vào `set` có độ phức tạp `O(1)`.

## 6. Tìm vị trí chèn phụ kiện

Danh sách được sắp xếp theo `(giá, mã)`.

Sử dụng tìm kiếm nhị phân để xác định vị trí chèn phù hợp, so sánh theo cặp `(price, code)`.

Sau đó dùng `catalog.insert(position, item)` để thêm phụ kiện vào danh sách.

- Tìm vị trí bằng tìm kiếm nhị phân: `O(log n)`.
- Chèn vào list: `O(n)` do cần dịch chuyển các phần tử.

Vì vậy, tổng độ phức tạp của thao tác thêm là `O(n)`.

## 7. Bảng độ phức tạp

| Chức năng | Độ phức tạp thời gian |
|---|---|
| Hiển thị danh sách | `O(n)` |
| Kiểm tra số tiền | `O(1)` |
| Tìm cặp đúng ngân sách | `O(n)` |
| Tìm cặp gần ngân sách | `O(n)` |
| Kiểm tra mã bằng set | Trung bình `O(1)` |
| Tìm vị trí chèn | `O(log n)` |
| Chèn phụ kiện vào list | `O(n)` |

## 8. Kết luận

Chương trình sử dụng danh sách đã sắp xếp, thuật toán hai con trỏ, tìm kiếm nhị phân và `set` để xử lý việc ghép và thêm phụ kiện.

Các hàm nghiệp vụ chỉ xử lý dữ liệu và trả kết quả hoặc phát sinh lỗi. Hàm `main()` chịu trách nhiệm nhập dữ liệu, hiển thị kết quả và bắt lỗi.

Cách tổ chức này giúp chương trình dễ kiểm tra, dễ bảo trì và đáp ứng yêu cầu hiệu năng của bài toán.