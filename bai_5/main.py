"""Chương trình menu dòng lệnh ghép phụ kiện theo ngân sách FPT Shop. Chạy: python main.py"""
from ghep_phu_kien import make_catalog, money, check_amount, exact_pair, closest_pair, add_item


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== FPT SHOP - GHÉP PHỤ KIỆN THEO NGÂN SÁCH =====")
    print("1. Xem danh mục")
    print("2. Ghép vừa đúng ngân sách")
    print("3. Ghép sát ngân sách nhất")
    print("4. Thêm phụ kiện")
    print("5. Thoát")


def label(pair):
    """Có sẵn. "FS201 Ốp lưng (150.000đ) + FS202 Sạc dự phòng (650.000đ)"."""
    return " + ".join("%s %s (%s)" % (code, name, money(price)) for price, code, name in pair)

def show(catalog):

    for i, item in enumerate(catalog, start=1):
        print(f"{i}. {item[1]} | {item[2]} | {money(item[0])}")

    print(f"Có {len(catalog)} phụ kiện")


def exact(catalog):
    budget = input("Ngân sách: ")

    try:
        budget = check_amount(budget)

        pair, step = exact_pair(catalog, budget)

        if (pair is None):
            print(f"{money(budget)}: không có hai món nào vừa đúng, {step} bước")
        else:
            print(f"{money(budget)}: {label(pair)}, {step} bước")

    except ValueError as e:
        print(f"Lỗi: {e}")


def closest(catalog):
    budget = input("Ngân sách: ")

    try:
        budget = check_amount(budget)

        pair = closest_pair(catalog, budget)

        if (pair is None):
            print(f"{money(budget)}: không đủ mua hai món")
        else:
            total = pair[0][0] + pair[1][0]

            print(f"{money(budget)}: {label(pair)}, còn dư {money(budget - total)}")

    except ValueError as e:
        print(f"Lỗi: {e}")

def add(catalog):
    codes = {code for price, code, name in catalog}

    price = input("Nhập giá tiền: ")
    code = input("Nhập mã phụ kiện: ")
    name = input("Nhập tên phụ kiện: ")

    try:
        item, position = add_item(catalog, codes, price, code, name)
        print(f"Đã thêm {item[1]} ở vị trí {position + 1}")
        
    except ValueError as e:
        print(f"Lỗi: {e}")

def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    catalog = make_catalog()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        match choice:
            case "1":
                show(catalog)
            case "2":
                exact(catalog)
            case "3":
                closest(catalog)
            case "4":
                add(catalog)
            case "5":
                print(f"Danh mục có {len(catalog)} phụ kiện. Tạm biệt!")
                break
            case _:
                print("Lỗi: Lựa chọn không hợp lệ!!")


if __name__ == "__main__":
    main()
