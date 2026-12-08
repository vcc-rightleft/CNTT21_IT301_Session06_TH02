
# Phân tích lỗi: hàng chờ đặt xe tại sân bay

## 1. Chạy tay kịch bản với mã hiện tại

| Thao tác | Nội dung hàng sau thao tác | Kết quả trả về |
|---|---|---|
| join YC01..YC04 | [YC01, YC02, YC03, YC04] | None |
| serve() lần 1 | [YC01, YC02, YC03] | YC04 |
| serve() lần 2 | [YC01, YC02] | YC03 |
| position("YC04") | [YC01, YC02] | ValueError |

## 2. serve đúng; Big-O; hàng 300 và 200.000 người

```python
def serve(self):
    if not self._items:
        return None
    return self._items.pop(0)
```

Sử dụng pop(0) để lấy và xóa phần tử đầu danh sách,
đảm bảo người đặt trước được phục vụ trước.

- Độ phức tạp thời gian: O(n).
- Độ phức tạp bộ nhớ phụ: O(1).
- Hàng 300 người: dịch chuyển 299 tham chiếu.
- Hàng 200.000 người: dịch chuyển 199.999 tham chiếu.

## 3. position: vì sao nhỏ hơn một; mã không có

Hàm index() trả về chỉ số bắt đầu từ 0, trong khi
số thứ tự của hành khách bắt đầu từ 1.

Vì vậy, cần cộng thêm 1 vào kết quả của index().

Khi mã không tồn tại, index() phát sinh ValueError.

## 4. cancel

Hàm remove() phát sinh ValueError khi mã cần hủy
không tồn tại, đã được phục vụ hoặc đã bị hủy.

Sử dụng try/except để xử lý lỗi:

- Xóa thành công: trả True.
- Không tìm thấy mã: trả False.

```python
def cancel(self, code):
    try:
        self._items.remove(code)
        return True
    except ValueError:
        return False
```

## 5. Số phần tử phải xét trong trường hợp xấu nhất
Trường hợp xấu nhất xảy ra khi mã nằm cuối hàng
hoặc không tồn tại trong danh sách.

Ngoài việc tìm kiếm, cancel() còn phải dịch chuyển
các phần tử phía sau vị trí bị xóa nếu có.

Sử dụng try/except giúp tránh phải tìm kiếm hai lần.

## 6. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Sau khi sửa |
|---|---|---|
| Hàng rỗng, serve() | None | None |
| [YC01, YC02], cancel("YC09") | False | False |
| [YC01, YC02, YC03], position("YC01") | 1 | 1 |
| [YC01, YC02, YC03], position("YC03") | 3 | 3 |
