# PHÂN TÍCH BÀI TẬP – CGV SEAT MAP CLI

## 1. Phân tích yêu cầu

Xây dựng chương trình quản lý sơ đồ ghế phòng chiếu CGV bằng Python.

Phòng chiếu có 5 hàng (A, B, C, D, E), mỗi hàng có 10 ghế.

Mỗi ghế có hai trạng thái:
- "." : Ghế còn trống.
- "X" : Ghế đã được đặt.

Các chức năng chính:
1. Xem sơ đồ ghế và số ghế còn trống.
2. Đặt ghế.
3. Hủy ghế.
4. Tìm khối ghế trống liền nhau cho nhóm khách.
5. Thoát chương trình.

## 2. Input và Output của từng chức năng

### Chức năng 1: Xem sơ đồ ghế

Input:
- Không cần nhập dữ liệu.

Output:
- Hiển thị sơ đồ phòng chiếu.
- Hiển thị tổng số ghế còn trống trên tổng số ghế.

Trường hợp thường:
- Phòng có 50 ghế, ban đầu đã đặt 6 ghế.
- Kết quả: Còn trống 44/50 ghế.

### Chức năng 2: Đặt ghế

Input:
- Tên ghế, ví dụ: C5 hoặc a5.

Output:
- Thành công: Đã đặt ghế C5.
- Thất bại: Hiển thị thông báo lỗi phù hợp.

Các trường hợp kiểm tra:
- Tên ghế không hợp lệ như 5B, CC5 hoặc chuỗi rỗng: Lỗi: Ghế không hợp lệ.
- Ghế ngoài phòng như F1, A11, A0: Lỗi: Ghế ngoài phòng chiếu.
- Ghế đã có người đặt: Lỗi: Ghế C5 đã có người đặt.

### Chức năng 3: Hủy ghế

Input:
- Tên ghế cần hủy.

Output:
- Thành công: Đã hủy ghế C5.
- Ghế chưa được đặt: Lỗi: Ghế C5 chưa được đặt.
- Tên ghế sai: Hiển thị lỗi tương ứng với chức năng kiểm tra ghế.

### Chức năng 4: Tìm ghế ngồi cùng nhau

Input:
- Số người cần tìm, từ 1 đến 10.

Output:
- Nếu tìm thấy: Gợi ý: A5 đến A7.
- Nếu không tìm thấy: Không còn đủ ghế liền nhau.

Trường hợp nhập sai:
- Số người nhỏ hơn 1, lớn hơn 10 hoặc không phải số nguyên: Lỗi: Số người phải là số nguyên từ 1 đến 10.

Nguyên tắc tìm kiếm:
- Duyệt hàng A trước, sau đó đến B, C, D, E.
- Trong mỗi hàng, duyệt từ trái sang phải.
- Chọn khối ghế trống đầu tiên có đủ số lượng liên tiếp.

## 3. Phân tích lỗi tham chiếu của list hai chiều

### Cách tạo sai

```python
hall = [["."] * 3] * 2
```

Cách tạo này khiến hai hàng cùng tham chiếu đến một list con.

Sơ đồ tham chiếu:

```text
hall
 |
 +----> Hàng 0 ----+
 |                 |
 +----> Hàng 1 ----+----> [".", ".", "."]
```

Kiểm chứng:

```python
hall = [["."] * 3] * 2

print(hall[0] is hall[1])  # True

hall[0][0] = "X"
print(hall)
```

Kết quả:

```text
[['X', '.', '.'], ['X', '.', '.']]
```

Khi đặt một ghế ở hàng 0, hàng 1 cũng bị thay đổi vì hai hàng dùng chung một list.

### Cách tạo đúng

```python
hall = [["." for _ in range(3)] for _ in range(2)]
```

Sơ đồ tham chiếu:

```text
hall
 |
 +----> Hàng 0 ----> [".", ".", "."]
 |
 +----> Hàng 1 ----> [".", ".", "."]
```

Kiểm chứng:

```python
hall = [["." for _ in range(3)] for _ in range(2)]

print(hall[0] is hall[1])  # False

hall[0][0] = "X"
print(hall)
```

Kết quả:

```text
[['X', '.', '.'], ['.', '.', '.']]
```

Hai hàng có hai list riêng biệt nên thay đổi một hàng không ảnh hưởng đến hàng còn lại.

## 4. Công thức chuyển tên ghế thành chỉ số

Tên ghế gồm chữ cái hàng và số thứ tự ghế.

Ví dụ: C5.

- Chữ C tương ứng với chỉ số hàng 2.
- Số 5 tương ứng với chỉ số ghế 4.

Công thức:

```python
row = ord(seat[0]) - ord("A")
col = int(seat[1:]) - 1
```

Trong đó:
- `ord()` chuyển ký tự thành mã Unicode.
- Trừ `ord("A")` để đưa hàng A về chỉ số 0.
- Trừ 1 để đưa ghế 1 về chỉ số 0.

Ví dụ:

```python
seat = "C5"

row = ord(seat[0]) - ord("A")
col = int(seat[1:]) - 1

print(row, col)
```

Kết quả:

```text
2 4
```

Truy cập ghế bằng:

```python
hall[row][col]
```

## 5. Luồng hoạt động của chương trình

Bước 1: Tạo phòng chiếu bằng hàm `make_sample_hall()`.

Bước 2: Đặt sẵn các ghế A3, A4, C5, C6, C7, E1.

Bước 3: Hiển thị menu chức năng.

Bước 4: Nhận lựa chọn của người dùng.

Bước 5:
- Chọn 1: Hiển thị sơ đồ và số ghế trống.
- Chọn 2: Nhập tên ghế và thực hiện đặt ghế.
- Chọn 3: Nhập tên ghế và thực hiện hủy ghế.
- Chọn 4: Nhập số người và tìm khối ghế trống liền nhau.
- Chọn 5: Thoát chương trình.

Bước 6: Nếu dữ liệu không hợp lệ, thông báo lỗi và quay lại menu.

Bước 7: Lặp lại cho đến khi người dùng chọn 5.

## 6. Độ phức tạp thuật toán Big-O

Gọi:
- R là số hàng ghế.
- C là số ghế trong mỗi hàng.

### Đặt ghế – book()

Sau khi kiểm tra và chuyển tên ghế thành chỉ số, chương trình truy cập trực tiếp `hall[row][col]`.

Độ phức tạp: O(1).

### Đếm ghế trống – free_count()

Chương trình phải duyệt qua tất cả R hàng và C ghế để đếm ghế trống.

Độ phức tạp: O(R × C).

### Tìm khối ghế – find_block()

Chương trình duyệt từng hàng và kiểm tra các ghế liên tiếp để tìm khối đủ chỗ.

Trong trường hợp xấu nhất, phải kiểm tra toàn bộ sơ đồ.

Độ phức tạp: O(R × C).

## 7. Kết luận

Bài tập giúp hiểu cách sử dụng list hai chiều trong Python, phân biệt tham chiếu giữa các list con và cách truy cập phần tử bằng hai chỉ số.

Ngoài ra, bài tập rèn luyện kỹ năng kiểm tra dữ liệu đầu vào, thao tác đặt và hủy ghế, tìm kiếm tuần tự và phân tích độ phức tạp thuật toán.