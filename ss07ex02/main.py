
from ghe_cgv import (
    make_sample_hall,
    book,
    cancel,
    free_count,
    find_block,
    render
)


def show_menu():
    print("\n===== CGV VINCOM BÀ TRIỆU - PHÒNG 3 =====")
    print("1. Xem sơ đồ ghế")
    print("2. Đặt ghế")
    print("3. Hủy ghế")
    print("4. Tìm ghế ngồi cùng nhau")
    print("5. Thoát")


def show_hall(hall):
    render(hall)

    free, total = free_count(hall)
    print(f"Còn trống {free}/{total} ghế")


def book_seat(hall):
    seat = input("Ghế (ví dụ C5): ")

    try:
        result = book(hall, seat)
        print(f"Đã đặt ghế {result}.")
    except ValueError as error:
        print(f"Lỗi: {error}")


def cancel_seat(hall):
    seat = input("Ghế cần hủy: ")

    try:
        result = cancel(hall, seat)
        print(f"Đã hủy ghế {result}.")
    except ValueError as error:
        print(f"Lỗi: {error}")


def search_block(hall):
    value = input("Số người: ").strip()

    try:
        if not value.isdigit():
            raise ValueError

        k = int(value)

        if k < 1 or k > 10:
            raise ValueError

        result = find_block(hall, k)

        if result is None:
            print("Không còn đủ ghế liền nhau.")
        else:
            first, last = result
            print(f"Gợi ý: {first} đến {last}")

    except ValueError:
        print("Lỗi: Số người phải là số nguyên từ 1 đến 10")


def main():
    hall = make_sample_hall()

    while True:
        show_menu()

        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            show_hall(hall)

        elif choice == "2":
            book_seat(hall)

        elif choice == "3":
            cancel_seat(hall)

        elif choice == "4":
            search_block(hall)

        elif choice == "5":
            print("Đã thoát. Chúc quý khách xem phim vui vẻ!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
