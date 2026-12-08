from lo_trinh import make_route, insert_stop, remove_stop, reverse_route, rotate_route


def show_menu():
    print()
    print("===== AHAMOVE - LỘ TRÌNH HÔM NAY =====")
    print("1. Xem lộ trình")
    print("2. Chèn điểm dừng")
    print("3. Xóa điểm dừng")
    print("4. Sắp lại lộ trình")
    print("5. Thoát")


def read_pos(prompt):
    text = input(prompt).strip()
    try:
        return int(text)
    except ValueError:
        raise ValueError("Vị trí phải là số nguyên")


def show_route(route):
    if not route:
        print("Lộ trình trống.")
        return
    print(" -> ".join(f"{i}. {name}" for i, name in enumerate(route, start=1)))


def do_insert(route):
    pos = read_pos("Vị trí chèn: ")
    name = input("Tên điểm dừng: ")
    shifts = insert_stop(route, pos, name)
    print(f"Đã chèn vào vị trí {pos} (dịch {shifts} điểm).")


def do_remove(route):
    pos = read_pos("Vị trí xóa: ")
    name, shifts = remove_stop(route, pos)
    print(f"Đã xóa {name} (dịch {shifts} điểm).")


def do_reorder(route):
    print("1. Đảo ngược lộ trình")
    print("2. Bắt đầu từ điểm thứ k")
    choice = input("Chọn cách sắp (1-2): ").strip()
    if choice == "1":
        swaps = reverse_route(route)
        print(f"Đã đảo ngược ({swaps} lần đổi chỗ).")
    elif choice == "2":
        k = read_pos("Bắt đầu từ điểm thứ: ")
        swaps = rotate_route(route, k)
        print(f"Đã xoay ({swaps} lần đổi chỗ).")
    else:
        print("Lựa chọn không hợp lệ.")


def main():
    route = make_route()
    actions = {"1": show_route, "2": do_insert, "3": do_remove, "4": do_reorder}
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
            if choice == "5":
                print("Chúc tài xế giao hàng thuận lợi!")
                break
            if choice not in actions:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
                continue
            actions[choice](route)
        except ValueError as error:
            print(f"Lỗi: {error}")
        except (EOFError, KeyboardInterrupt):
            print()
            print("Chúc tài xế giao hàng thuận lợi!")
            break


if __name__ == "__main__":
    main()