"""Nghiệp vụ sơ đồ ghế phòng chiếu CGV."""

BOOKED = ["A3", "A4", "C5", "C6", "C7", "E1"]


def make_hall(rows, cols):
    if type(rows) is not int or type(cols) is not int:
        raise ValueError("Kích thước phòng không hợp lệ")
    if not 1 <= rows <= 26 or not 1 <= cols <= 30:
        raise ValueError("Kích thước phòng không hợp lệ")
    # Mỗi hàng là một list riêng
    return [["."] * cols for _ in range(rows)]


def make_sample_hall():
    """Có sẵn. Phòng 5 hàng x 10 ghế với các ghế trong BOOKED đã đặt."""
    hall = make_hall(5, 10)
    for seat in BOOKED:
        book(hall, seat)
    return hall


def render(hall):
    """Có sẵn. Chuỗi nhiều dòng vẽ sơ đồ, ví dụ "A  . . X X . . . . . .", dòng cuối là màn hình."""
    lines = [f"{chr(65 + r)}  " + " ".join(row) for r, row in enumerate(hall)]
    return "\n".join(lines + ["   " + "MÀN HÌNH".center(2 * len(hall[0]) - 1, "=")])


def parse_seat(hall, text):
    text = text.strip().upper()
    # Kiểm tra định dạng tên ghế
    if (len(text) < 2 or not "A" <= text[0] <= "Z"
            or not text[1:].isascii() or not text[1:].isdigit()):
        raise ValueError("Ghế không hợp lệ")
    # Chuyển tên ghế thành chỉ số
    row = ord(text[0]) - ord("A")
    col = int(text[1:]) - 1
    if not 0 <= row < len(hall):
        raise ValueError("Ghế ngoài phòng chiếu")
    if not 0 <= col < len(hall[row]):
        raise ValueError("Ghế ngoài phòng chiếu")
    return row, col


def book(hall, text):
    row, col = parse_seat(hall, text)
    seat = f"{chr(65 + row)}{col + 1}"
    if hall[row][col] == "X":
        raise ValueError(f"Ghế {seat} đã có người đặt")
    hall[row][col] = "X"
    return seat


def cancel(hall, text):
    row, col = parse_seat(hall, text)
    seat = f"{chr(65 + row)}{col + 1}"
    if hall[row][col] == ".":
        raise ValueError(f"Ghế {seat} chưa được đặt")
    hall[row][col] = "."
    return seat


def free_count(hall):
    free = 0
    total = 0
    for row in hall:
        for seat in row:
            total += 1
            if seat == ".":
                free += 1
    return free, total


def find_block(hall, k):
    if k <= 0:
        return None
    for r, row in enumerate(hall):
        count = 0
        for c, seat in enumerate(row):
            if seat == ".":
                count += 1
            else:
                count = 0
            # Tìm được k ghế trống liên tiếp
            if count == k:
                first = f"{chr(65 + r)}{c - k + 2}"
                last = f"{chr(65 + r)}{c + 1}"
                return first, last
    return None
