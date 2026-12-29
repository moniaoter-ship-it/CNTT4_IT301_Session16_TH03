
# **Phân tích và thiết kế: lịch suất chiếu Galaxy**

## **1. Input / Output**

Chức năng 1: Xem suất chiếu

- Input: Chọn cách xếp theo giờ hoặc theo ghế trống.
- Output: In danh sách suất chiếu đã được sắp xếp và số lượt chạy.
- Lỗi: Nếu nhập khác 1 hoặc 2 thì báo lựa chọn không hợp lệ.

Chức năng 2: Thêm suất chiếu

- Input: Mã suất, tên phim, giờ chiếu, số ghế trống.
- Output: Thêm suất mới vào danh sách.
- Lỗi: Mã trống hoặc trùng, tên phim trống, giờ sai định dạng hoặc số ghế không hợp lệ.

Chức năng 3: Đặt vé

- Input: Mã suất và số vé muốn đặt.
- Output: Trừ số ghế trống sau khi đặt vé thành công.
- Lỗi: Mã suất không tồn tại, số vé không từ 1 đến 10 hoặc số vé lớn hơn số ghế còn lại.

Chức năng 4: Thoát

- Input: Chọn 4.
- Output: Kết thúc chương trình.

## **2. Luồng chương trình (cả menu phụ)**

Đầu tiên chương trình tạo danh sách suất chiếu và hiển thị menu chính.

Nếu chọn 1 thì hiện menu phụ để chọn cách sắp xếp. Chọn 1 thì xếp theo giờ tăng dần, chọn 2 thì xếp theo ghế trống giảm dần. Sau đó in danh sách và số lượt chạy.

Nếu chọn 2 thì nhập thông tin suất chiếu, kiểm tra dữ liệu. Nếu hợp lệ thì thêm vào danh sách.

Nếu chọn 3 thì nhập mã suất và số vé. Nếu hợp lệ thì trừ số ghế còn lại.

Nếu chọn 4 thì thoát chương trình. Nếu nhập sai thì thông báo lỗi và quay lại menu.

## **3. Hàm so sánh cho hai cách xếp**

- Theo giờ chiếu: Suất nào có giờ chiếu sớm hơn thì đứng trước. Nếu trùng giờ thì mã suất nhỏ hơn đứng trước.
- Theo ghế trống: Suất nào có nhiều ghế trống hơn thì đứng trước. Nếu bằng nhau thì mã suất nhỏ hơn đứng trước.

## **4. Bubble sort có cờ: giải thuật, lưu đồ, chạy tay**

Cách thực hiện:

- So sánh hai suất chiếu đứng cạnh nhau.
- Nếu sai thứ tự thì đổi chỗ hai suất.
- Mỗi lần đổi chỗ thì bật cờ swapped = True.
- Sau mỗi lượt kiểm tra cờ.
- Nếu không có lần đổi chỗ nào thì dừng chương trình sắp xếp.

Lưu đồ:

```plaintext
Bắt đầu
   |
Tạo danh sách
   |
So sánh hai phần tử
   |
Sai thứ tự?
  /    \
Có     Không
 |       |
Đổi chỗ  Bỏ qua
 |       |
Bật cờ   |
  \     /
Lặp đến hết
   |
Có đổi chỗ không?
  /       \
Có       Không
 |         |
Lượt tiếp  Kết thúc
```

Chạy tay theo giờ chiếu:

Ban đầu: S1, S2, S3, S4, S5

Lượt 1: S2, S3, S4, S1, S5

Lượt 2: S2, S3, S4, S1, S5

Lượt 3: S2, S3, S4, S1, S5

Lượt 4: S2, S3, S4, S1, S5

Kết quả: S2, S4, S3, S1, S5.

Lượt cuối không đổi chỗ vì danh sách đã đúng thứ tự. Tuy nhiên vẫn phải chạy một lượt để kiểm tra. Khi không có phần tử nào đổi chỗ thì thuật toán dừng.
