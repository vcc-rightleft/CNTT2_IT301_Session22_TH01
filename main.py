"""Chương trình menu dòng lệnh ghép sách theo phiếu quà tặng Fahasa. Chạy: python main.py"""
from phieu_qua import make_books, money, check_amount, find_pair, find_many, add_book


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== FAHASA - DÙNG HẾT PHIẾU QUÀ TẶNG =====")
    print("1. Xem sách")
    print("2. Tìm hai cuốn cho một phiếu")
    print("3. Tìm cho nhiều phiếu")
    print("4. Thêm sách")
    print("5. Thoát")


def show_pair(voucher, pair):
    """Có sẵn. In kết quả cho một phiếu."""
    if pair is None:
        print("Phiếu %s: không có hai cuốn nào vừa đúng" % money(voucher))
    else:
        print("Phiếu %s: %s %s + %s %s" % (money(voucher), pair[0][0], pair[0][1], pair[1][0], pair[1][1]))


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    # Khởi tạo một lần để các lượt tìm sau thấy sách vừa thêm.
    books = make_books()
    codes = {book[0] for book in books}

    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
            if choice == "1":
                for index, (code, name, price) in enumerate(books, start=1):
                    print(f"{index}. {code} | {name} | {money(price)}")
                print(f"Có {len(books)} cuốn")
            elif choice == "2":
                voucher = check_amount(input("Giá trị phiếu: "))
                show_pair(voucher, find_pair(books, voucher))
            elif choice == "3":
                text = input("Các giá trị phiếu (cách nhau bằng dấu ;): ")
                for voucher, pair in find_many(books, text):
                    show_pair(voucher, pair)
            elif choice == "4":
                code = input("Mã sách: ")
                name = input("Tên sách: ")
                price_text = input("Giá sách: ")
                code, name, price = add_book(books, codes, code, name, price_text)
                print(f"Đã thêm {code} | {name} | {money(price)}")
            elif choice == "5":
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        except ValueError as error:
            print("Lỗi:", error)
        except (EOFError, KeyboardInterrupt):
            print()
            break

    print(f"Kho có {len(books)} cuốn. Tạm biệt!")


if __name__ == "__main__":
    main()
