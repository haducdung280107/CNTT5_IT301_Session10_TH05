"""Chương trình menu dòng lệnh hàng đợi thanh toán MoMo. Chạy: python main.py"""
from thanh_toan import make_queue, money, submit, process, bench_drain, memory_report

SIZES = (20000, 40000, 80000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== MOMO - HÀNG ĐỢI THANH TOÁN =====")
    print("1. Xem hàng đợi")
    print("2. Gửi yêu cầu")
    print("3. Xử lý yêu cầu")
    print("4. Đo ba cách cài hàng đợi")
    print("5. Thoát")


def _show_queue(queue):
    for code, phone, amount in queue.requests:
        print(f"{code} | {phone} | {money(amount)}")
    print(f"Đang chờ: {len(queue.requests)} yêu cầu")


def _submit_request(queue):
    phone = input("Số điện thoại: ")
    amount_text = input("Số tiền: ")
    code, _, amount = submit(queue, phone, amount_text)
    print(f"Đã nhận {code}: {money(amount)}.")


def _process_requests(queue):
    k_text = input("Số lượng cần xử lý: ")
    handled = process(queue, k_text)
    for code, _, amount in handled:
        print(f"Đã xử lý {code}: {money(amount)}")


def _benchmark_queues():
    rows = bench_drain(SIZES)
    print("n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)")
    for n, ms_list, ms_linked, ms_deque in rows:
        print(f"{n} | {ms_list:.1f} | {ms_linked:.1f} | {ms_deque:.1f}")
    list_bytes, deque_bytes = memory_report(80000)
    print(f"80000 phần tử: list {list_bytes} byte, deque {deque_bytes} byte")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    queue = make_queue()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        try:
            if choice == "1":
                _show_queue(queue)
            elif choice == "2":
                _submit_request(queue)
            elif choice == "3":
                _process_requests(queue)
            elif choice == "4":
                _benchmark_queues()
            elif choice == "5":
                print("MoMo cảm ơn bạn!")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        except ValueError as error:
            print(f"Lỗi: {error}")


if __name__ == "__main__":
    main()
