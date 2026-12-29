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
    while True:
        show_menu()
        books = make_books()
        choice = input("Nhập lựa chọn của bạn: ")
        match choice:
            case "1":
                
                count = 0
                print("=== DANH SACH SÁCH ===")
                for book in books:
                    count += 1
                    print("%s | %s | %s" % (book[0], book[1], money(book[2])))
                print(f"Có {count} Cuốn sách ")
            case "2":
               
                voucher = check_amount(input("Nhập giá trị phiếu: "))
                pair = find_pair(books, voucher)
                show_pair(voucher, pair)
            case "3":
                pass
            case "4":
                pass
            case "5":
                print("Cảm ơn bạn đã sử dụng tính năng")
                break
            case _:
                print("Lựa chọn không hợp lệ vui lòng chọn lại!")
                

if __name__ == "__main__":
    main()
