# Phân tích và thiết kế: lộ trình Ahamove

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem lộ trình | Không | `1. Kho Quận 1 -> 2. Chợ Bến Thành -> ...` | Lộ trình rỗng: `Lộ trình trống.` |
| 2. Chèn điểm dừng | Vị trí (str → int), tên (str) | `Đã chèn vào vị trí <i> (dịch <k> điểm).` Chèn ở cuối dịch 0, ở đầu dịch n (Bẫy 1) | `Lỗi: Vị trí phải là số nguyên`; `Lỗi: Vị trí phải từ 1 đến <n + 1>`; `Lỗi: Tên điểm dừng phải có từ 1 đến 40 ký tự` |
| 3. Xóa điểm dừng | Vị trí (str → int) | `Đã xóa <tên> (dịch <k> điểm).` Xóa điểm cuối dịch 0 (Bẫy 1) | `Lỗi: Vị trí phải là số nguyên`; `Lỗi: Vị trí phải từ 1 đến <n>` (lộ trình rỗng: `... từ 1 đến 0`) |
| 4. Sắp lại (menu phụ) | Lựa chọn (str); với `2` thêm k (str → int) | `1`: `Đã đảo ngược (<s> lần đổi chỗ).`; `2`: `Đã xoay (<s> lần đổi chỗ).` k = 1 giữ nguyên, k = n đưa điểm cuối lên đầu (Bẫy 3) | Menu phụ sai: `Lựa chọn không hợp lệ.`; k sai: `Lỗi: Vị trí phải là số nguyên` / `Lỗi: Vị trí phải từ 1 đến <n>` |
| 5. Thoát | Không | `Chúc tài xế giao hàng thuận lợi!` | — |
| Menu chính | Lựa chọn (str) | Gọi chức năng tương ứng | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

Mọi kiểm tra (vị trí, tên) chạy trước khi sửa list, nên khi có lỗi lộ trình giữ nguyên.

## 2. Luồng chương trình

```
route = make_route()
lặp:
    in menu, đọc lựa chọn
    nếu "5": in lời chào, dừng
    nếu không thuộc 1-4: in thông báo menu sai, quay lại
    thử:
        1: in các điểm nối bằng " -> "
        2: đọc vị trí (read_pos), đọc tên → insert_stop
             kiểm tra vị trí 1..n+1, kiểm tra tên
             thêm một ô cuối; i từ n lùi về pos: route[i] = route[i-1]   (dịch từ cuối về)
             route[pos-1] = tên
        3: đọc vị trí → remove_stop
             kiểm tra vị trí 1..n; lưu tên
             i từ pos-1 tiến tới n-2: route[i] = route[i+1]             (dịch từ trước ra sau)
             pop() bỏ ô cuối
        4: menu phụ
             1 → reverse_route = reverse_range(0, n-1)
             2 → đọc k → rotate_route: đảo [0..k-2], đảo [k-1..n-1], đảo [0..n-1]
             khác → "Lựa chọn không hợp lệ."
    bắt ValueError: in "Lỗi: <thông báo>"
    bắt EOFError: in lời chào, dừng
```

Bẫy 2: khi chèn phải dịch từ cuối về, vì nếu đi từ trái sang thì `route[pos]` bị ghi đè trước khi kịp chép sang phải. Khi xóa thì ngược lại: đi từ trước ra sau, mỗi ô nhận giá trị của ô kế tiếp, và ô đó chưa bị ghi.

## 3. Số điểm phải dịch

Lộ trình có n điểm. Chèn ở vị trí p dịch n − p + 1 điểm; xóa ở vị trí p dịch n − p điểm.

| Thao tác | Vị trí 1 | Giữa | Cuối | Big-O |
|---|---|---|---|---|
| Chèn | n | khoảng n/2 | 0 (vị trí n + 1) | O(n), ở cuối O(1) |
| Xóa | n − 1 | khoảng n/2 | 0 (vị trí n) | O(n), ở cuối O(1) |

## 4. Xoay bằng ba lần đảo

Chạy tay với 5 điểm mẫu, k = 3:

| Bước | Lộ trình sau bước | Đổi chỗ |
|---|---|---|
| Ban đầu | Kho Quận 1, Chợ Bến Thành, Nhà thờ Đức Bà, Landmark 81, Thảo Điền | |
| Đảo đoạn đầu [0..1] | Chợ Bến Thành, Kho Quận 1, Nhà thờ Đức Bà, Landmark 81, Thảo Điền | 1 |
| Đảo đoạn sau [2..4] | Chợ Bến Thành, Kho Quận 1, Thảo Điền, Landmark 81, Nhà thờ Đức Bà | 1 |
| Đảo cả list [0..4] | Nhà thờ Đức Bà, Landmark 81, Thảo Điền, Kho Quận 1, Chợ Bến Thành | 2 |

Tổng: 4 lần đổi chỗ.

Vì sao đúng: gọi A là k − 1 điểm đầu, B là phần còn lại; cần biến AB thành BA. Đảo từng đoạn cho Aᴿ Bᴿ. Đảo cả list đảo luôn thứ tự hai khối: (Aᴿ Bᴿ)ᴿ = (Bᴿ)ᴿ (Aᴿ)ᴿ = B A. Mỗi khối bị đảo hai lần nên về lại thứ tự ban đầu, còn hai khối đã đổi chỗ cho nhau.

Số lần đổi chỗ: ⌊(k − 1)/2⌋ + ⌊(n − k + 1)/2⌋ + ⌊n/2⌋, xấp xỉ n, nên thời gian O(n). Với 200.000 điểm, k = 100.001: 50.000 + 50.000 + 100.000 = 200.000 lần đổi chỗ (Bẫy 4).

Bộ nhớ phụ: chỉ vài biến chỉ số và một biến tạm khi đổi chỗ, tức O(1). Cách cắt lát `route[k-1:] + route[:k-1]` tạo hai list con và một list mới, tốn O(n) bộ nhớ phụ (với 200.000 điểm là thêm khoảng 400.000 tham chiếu).