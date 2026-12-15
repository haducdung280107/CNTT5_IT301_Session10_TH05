# Phân tích và thiết kế: hàng đợi thanh toán MoMo

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem hàng đợi | Không nhập | Từng dòng `<mã> \| <sđt> \| <tiền>` và `Đang chờ: <n> yêu cầu` | Hàng trống: `Đang chờ: 0 yêu cầu` |
| 2. Gửi yêu cầu | Số điện thoại (`str`), số tiền (`str`) | `Đã nhận <mã>: <tiền>.` | SĐT sai: `Lỗi: Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0`; tiền sai: `Lỗi: Số tiền phải là số nguyên từ 1.000 đến 50.000.000` |
| 3. Xử lý yêu cầu | Số lượng `k` (`str` -> `int`) | Các yêu cầu đã xử lý theo thứ tự gửi | `k` không phải số nguyên dương: `Lỗi: Số yêu cầu phải là số nguyên dương`; hàng trống: `Lỗi: Không có yêu cầu đang chờ` |
| 4. Đo ba cách cài hàng đợi | Không nhập | Bảng `n`, thời gian (`ms`), và `80000 phần tử: list <x> byte, deque <y> byte` | Dựng dữ liệu ngoài phần đo giờ |
| 5. Thoát / Menu chính | Lựa chọn (`str`) | Thoát chương trình | Chọn sai menu: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. Khởi tạo `queue = make_queue()`.
2. Lặp in menu chính (`1`–`5`) và đọc lựa chọn:
   - `1`: in từng yêu cầu `<mã> | <sđt> | <money(tiền)>` và `Đang chờ: <len(queue.requests)> yêu cầu`.
   - `2`: đọc SĐT và số tiền, gọi `submit(queue, phone, amount)`, in `Đã nhận <ma>: <money(tien)>.`.
   - `3`: đọc `k`, gọi `process(queue, k_text)`, in từng yêu cầu đã xử lý.
   - `4`: gọi `bench_drain(SIZES)` và `memory_report(80000)`, in bảng `ms` và số byte.
   - `5`: thoát vòng lặp.
   - Khác `1`–`5`: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`.
   - Bắt `ValueError` và in `Lỗi: {error}`.

## 3. Thời gian

| Cách | Lấy một phần tử (Big-O) | Lấy hết n phần tử (Big-O) |
|---|---|---|
| `list.pop(0)` | $O(n)$ (dời phần tử sau sang trái) | $O(n^2)$ |
| `LinkedQueue` | $O(1)$ (`dequeue` đổi con trỏ `head`) | $O(n)$ |
| `deque.popleft` | $O(1)$ (lấy đầu vòng đôi) | $O(n)$ |

Phiên bản Python, máy đo: Python 3.12, máy cá nhân

| n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms) |
|---|---|---|---|
| 20.000 | 26.5 | 3.4 | 0.4 |
| 40.000 | 122.0 | 6.8 | 0.8 |
| 80.000 | 510.0 | 14.2 | 1.6 |

- Khi `n` gấp đôi: `list.pop(0)` tăng khoảng ~4 lần (khớp $O(n^2)$), còn `LinkedQueue` và `deque` tăng khoảng ~2 lần (khớp $O(n)$).

## 4. Bộ nhớ

- Với `80.000` phần tử: `sys.getsizeof` của `list` khoảng `640.056` byte và của `deque` khoảng `660.624` byte (xấp xỉ nhau vì cùng lưu mảng tham chiếu tới đối tượng).
- `LinkedQueue` tự cài: nhanh hơn `list.pop(0)` nhưng chậm hơn `deque` do mỗi phần tử tạo thêm một đối tượng `Node` (tốn thêm bộ nhớ và chi phí cấp phát) và phải tự viết/bảo trì mã quản lý `head`, `tail`, `_size`.

## 5. Kết luận

Ví MoMo nên dùng **`collections.deque`** cho hàng đợi thanh toán vì thao tác `append` và `popleft` đều $O(1)$, tốc độ thực tế nhanh vượt trội, bộ nhớ gọn gàng và không phải tự bảo trì cấu trúc node như `LinkedQueue`.
