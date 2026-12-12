
def make_hall(rows, cols):
    if (
        type(rows) is not int
        or type(cols) is not int
        or not 1 <= rows <= 26
        or not 1 <= cols <= 30
    ):
        raise ValueError("Kích thước phòng không hợp lệ")

    return [["." for _ in range(cols)] for _ in range(rows)]


def make_sample_hall():
    """Tạo phòng chiếu mẫu 5 hàng x 10 ghế."""
    hall = make_hall(5, 10)

    for seat in ["A3", "A4", "C5", "C6", "C7", "E1"]:
        row, col = parse_seat(hall, seat)
        hall[row][col] = "X"

    return hall


def parse_seat(hall, seat):
    """Chuyển tên ghế thành chỉ số hàng và cột."""
    if not isinstance(seat, str):
        raise ValueError("Ghế không hợp lệ")

    seat = seat.strip().upper()

    if len(seat) < 2:
        raise ValueError("Ghế không hợp lệ")

    row_char = seat[0]
    col_text = seat[1:]

    if not ("A" <= row_char <= "Z") or not col_text.isdigit():
        raise ValueError("Ghế không hợp lệ")

    row = ord(row_char) - ord("A")
    col = int(col_text) - 1

    if row >= len(hall) or col < 0 or col >= len(hall[0]):
        raise ValueError("Ghế ngoài phòng chiếu")

    return row, col


def book(hall, seat):
    """Đặt ghế."""
    row, col = parse_seat(hall, seat)
    seat = seat.strip().upper()

    if hall[row][col] == "X":
        raise ValueError(f"Ghế {seat} đã có người đặt")

    hall[row][col] = "X"
    return seat


def cancel(hall, seat):
    """Hủy ghế."""
    row, col = parse_seat(hall, seat)
    seat = seat.strip().upper()

    if hall[row][col] == ".":
        raise ValueError(f"Ghế {seat} chưa được đặt")

    hall[row][col] = "."
    return seat


def free_count(hall):
    """Trả về số ghế trống và tổng số ghế."""
    total = 0
    free = 0

    for row in hall:
        for seat in row:
            total += 1
            if seat == ".":
                free += 1

    return free, total


def find_block(hall, k):
    """Tìm khối k ghế trống liền nhau đầu tiên."""
    if isinstance(k, bool) or not isinstance(k, int):
        return None

    if k <= 0 or not hall or k > len(hall[0]):
        return None

    for r, row in enumerate(hall):
        count = 0
        start = 0

        for c, seat in enumerate(row):
            if seat == ".":
                if count == 0:
                    start = c

                count += 1

                if count == k:
                    first = chr(ord("A") + r) + str(start + 1)
                    last = chr(ord("A") + r) + str(c + 1)
                    return first, last
            else:
                count = 0

    return None


def render(hall):
    """In sơ đồ ghế."""
    for r, row in enumerate(hall):
        name = chr(ord("A") + r)
        print(f"{name}  {' '.join(row)}")

    print("   ======MÀN HÌNH======")
