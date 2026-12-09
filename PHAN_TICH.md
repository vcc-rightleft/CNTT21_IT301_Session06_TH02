# Phân tích và thiết kế: sơ đồ ghế CGV

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem sơ đồ | Lựa chọn (str) | Sơ đồ và Còn trống a/n ghế | Không có; phòng mẫu còn 44/50 ghế |
| 2. Đặt ghế | Tên ghế (str) | Đã đặt ghế A5. | Lỗi: Ghế không hợp lệ; Lỗi: Ghế ngoài phòng chiếu; Lỗi: Ghế A5 đã có người đặt |
| 3. Hủy ghế | Tên ghế (str) | Đã hủy ghế C6. | Lỗi: Ghế không hợp lệ; Lỗi: Ghế ngoài phòng chiếu; Lỗi: Ghế C6 chưa được đặt |
| 4. Tìm ghế liền nhau | Số người k (int) | Gợi ý: A5 đến A7 hoặc Không còn đủ ghế liền nhau. | Lỗi: Số người phải là số nguyên từ 1 đến 10 |
| 5. Thoát | Lựa chọn (str) | Chúc quý khách xem phim vui vẻ! | Không có |
| Menu chính | Lựa chọn (str) | Thực hiện chức năng tương ứng | Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. |
| Tạo phòng (hàm nghiệp vụ) | rows, cols (int) | List hai chiều, mỗi hàng độc lập | ValueError: Kích thước phòng không hợp lệ |

## 2. Luồng chương trình

1. Khởi tạo phòng mẫu 5 hàng × 10 ghế bằng `make_sample_hall()`.
2. In menu và đọc lựa chọn.
3. Chọn 1: vẽ sơ đồ và đếm ghế trống. Chọn 2: đặt ghế. Chọn 3: hủy ghế. Chọn 4: tìm khối ghế trống đầu tiên. Chọn 5: thoát.
4. Nếu dữ liệu sai, in thông báo lỗi, không làm thay đổi dữ liệu.
5. Quay lại menu sau mỗi thao tác, trừ khi chọn thoát.

## 3. Sơ đồ tham chiếu; kiểm chứng bằng is

Cách sai: `[ ["."] * 3 ] * 2`

```text
hall[0] ──┐
          ├──> [".", ".", "."]
hall[1] ──┘
```

Hai hàng cùng tham chiếu đến một list, nên thay đổi ghế của hàng A làm thay đổi hàng B.

Cách đúng: `[["."] * 3 for _ in range(2)]`

```text
hall[0] ─────> [".", ".", "."]
hall[1] ─────> [".", ".", "."]
```

```python
wrong = [["."] * 3] * 2
right = [["."] * 3 for _ in range(2)]
print(wrong[0] is wrong[1])  # True
print(right[0] is right[1])  # False
wrong[0][2] = "X"
right[0][2] = "X"
print(wrong)  # [['.', '.', 'X'], ['.', '.', 'X']]
print(right)  # [['.', '.', 'X'], ['.', '.', '.']]
```

## 4. Công thức chỉ số và Big-O

Với ghế C5: `row = ord('C') - ord('A') = 2`; `col = 5 - 1 = 4`. Ghế C5 tương ứng `hall[2][4]`.

Gọi R là số hàng, C là số ghế mỗi hàng. Với tên ghế có độ dài giới hạn của bài:

| Thao tác | Big-O theo R, C | Lý do |
|---|---|---|
| Tạo phòng | O(R × C) | Khởi tạo tất cả ghế |
| Đặt ghế | O(1) | Truy cập trực tiếp theo hai chỉ số |
| Hủy ghế | O(1) | Truy cập trực tiếp theo hai chỉ số |
| Đếm ghế trống | O(R × C) | Duyệt tất cả ghế |
| Tìm khối ghế | O(R × C) | Mỗi hàng duyệt một lượt, đặt lại biến đếm khi gặp X |

Tìm khối ghế dùng bộ nhớ phụ O(1). Khi biến đếm đạt k, trả về ghế đầu và ghế cuối; không tìm thấy thì trả None. Ví dụ k=3 trên phòng mẫu: A1–A2 chỉ có 2 ghế; gặp A3 và A4 thì đặt lại bộ đếm; đến A7 đủ 3 ghế liên tiếp, trả A5–A7. Với k=10, trả B1–B10. Sau khi đặt A6, k=4 trả A7–A10.
