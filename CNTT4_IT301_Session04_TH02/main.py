"""Chương trình menu dòng lệnh tiết kiệm tích lũy Techcombank. Chạy: python main.py"""
from tiet_kiem import money, parse_money, parse_rate, balance_after, months_to_reach, yearly_table


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== TECHCOMBANK - TIẾT KIỆM TÍCH LŨY =====")
    print("1. Nhập tiền gửi và lãi suất")
    print("2. Số dư sau n tháng")
    print("3. Số tháng để đạt mục tiêu")
    print("4. Bảng số dư cuối mỗi năm")
    print("5. Thoát")


def read_count(prompt, low, high, message):
    """Đọc một số nguyên từ low đến high; sai báo ValueError(message)."""
    text = input(prompt).strip()
    # isdecimal() loại chữ, số âm, số thập phân và chuỗi rỗng
    if not text.isdecimal() or not low <= int(text) <= high:
        raise ValueError(message)
    return int(text)


def print_table(balances, year=1):
    """In bảng số dư từ năm year trở đi (cũng dùng đệ quy cho đồng bộ)."""
    if year > len(balances):
        return
    # List đánh số từ 0 nên năm thứ year nằm ở vị trí year - 1
    print(f"Năm {year}: {money(balances[year - 1])}")
    print_table(balances, year + 1)


def main():
    """Vòng lặp menu. Chức năng 2-4 cần nhập thông tin ở chức năng 1 trước."""
    # None nghĩa là khách chưa nhập thông tin
    principal = None
    rate_bp = None

    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()

            if choice == "5":
                print("Cảm ơn quý khách đã sử dụng dịch vụ Techcombank!")
                break

            if choice == "1":

                new_principal = parse_money(input("Tiền gửi (đồng): "))
                new_rate = parse_rate(input("Lãi suất (%/năm): "))
                principal, rate_bp = new_principal, new_rate
                print(f"Đã lưu: gửi {money(principal)}, lãi {rate_bp / 100:.2f}%/năm.")

            elif choice not in ("2", "3", "4"):
                print("Lỗi: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")

            elif principal is None:
                print("Chưa nhập tiền gửi và lãi suất (chức năng 1).")

            elif choice == "2":
                months = read_count("Số tháng: ", 1, 600,
                                    "Số tháng phải là số nguyên từ 1 đến 600")
                balance = balance_after(principal, rate_bp, months)
                print(f"Sau {months} tháng: {money(balance)}")

            elif choice == "3":
                target = parse_money(input("Số tiền mục tiêu (đồng): "))
                months = months_to_reach(principal, rate_bp, target)
                print(f"Cần {months} tháng để đạt {money(target)}.")

            else:  # còn lại là chức năng 4
                years = read_count("Số năm: ", 1, 50,
                                   "Số năm phải là số nguyên từ 1 đến 50")
                print_table(yearly_table(principal, rate_bp, years))

        except ValueError as error:
            # Mọi lỗi nhập sai hoặc lỗi nghiệp vụ đều về đây, sau đó quay lại menu
            print(f"Lỗi: {error}")
        except (EOFError, KeyboardInterrupt):
            # Người dùng bấm Ctrl+C hoặc hết dữ liệu nhập: thoát êm, không báo lỗi
            print()
            break


if __name__ == "__main__":
    main()