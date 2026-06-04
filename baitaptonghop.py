blood_inventory = [
    "BL001-Nguyen Van A-O+-250-31/12/2026",
    "BL002-Tran Thi B-A--350-15/11/2026",
    "BL003-Le Van C-AB+-250-20/10/2026"
]


def find_blood_bag_index(inventory, bag_id):
    """
    Tìm vị trí túi máu theo mã.
    """
    bag_id = bag_id.strip().upper()

    for index, record in enumerate(inventory):
        if record.startswith(bag_id + "-"):
            return index

    return -1


def display_inventory(inventory):
    """
    Hiển thị kho máu.
    """
    if len(inventory) == 0:
        print("Kho máu hiện chưa có túi máu nào.")
        return

    total_volume = 0

    print("--- DANH SÁCH KHO MÁU ---")
    print("Mã Túi | Người Hiến       | Nhóm Máu | Thể Tích | Ngày Hết Hạn")
    print("--------------------------------------------------------------")

    for record in inventory:
        data = record.split("-")

        bag_id = data[0]
        donor = data[1]
        volume = int(data[-2])
        expiry = data[-1]

        blood_type = "-".join(data[2:-2])

        total_volume += volume

        print(
            f"{bag_id:<6} | "
            f"{donor:<16} | "
            f"{blood_type:<8} | "
            f"{volume} ml".ljust(8) + " | "
            f"{expiry}"
        )

    print("--------------------------------------------------------------")
    print(f"Tổng thể tích máu trong kho: {total_volume} ml.")


def add_blood_bag(inventory):
    """
    Nhập túi máu mới.
    """
    print("\n--- NHẬP TÚI MÁU MỚI ---")

    bag_id = input("Nhập mã túi máu mới: ").strip().upper()

    if bag_id == "":
        print("\nLỗi: Mã túi máu không được để trống!")
        return

    if find_blood_bag_index(inventory, bag_id) != -1:
        print(f"\nLỗi: Mã túi máu {bag_id} đã tồn tại! Vui lòng nhập mã khác.")
        return

    donor = " ".join(
        input("Nhập tên người hiến: ").split()
    ).title()

    if donor == "":
        print("\nLỗi: Tên người hiến không được để trống!")
        return

    blood_type = input(
        "Nhập nhóm máu: "
    ).strip().upper()

    volume = input(
        "Nhập thể tích (ml): "
    ).strip()

    if not volume.isdigit() or int(volume) <= 0:
        print("\nLỗi: Thể tích phải là số nguyên lớn hơn 0!")
        return

    expiry = input(
        "Nhập ngày hết hạn (DD/MM/YYYY): "
    ).strip()

    new_record = "-".join([
        bag_id,
        donor,
        blood_type,
        volume,
        expiry
    ])

    inventory.append(new_record)

    print(f"\nThành công: Đã nhập túi máu {bag_id} vào kho!")
    print(new_record)


def update_expiry(inventory):
    """
    Gia hạn ngày hết hạn.
    """
    print("\n--- GIA HẠN / SỬA NGÀY HẾT HẠN ---")

    bag_id = input(
        "Nhập mã túi máu cần cập nhật: "
    ).strip().upper()

    if bag_id == "":
        print("\nLỗi: Mã túi máu không được để trống!")
        return

    index = find_blood_bag_index(inventory, bag_id)

    if index == -1:
        print(f"\nLỗi: Không tìm thấy túi máu {bag_id} trong kho!")
        return

    new_expiry = input(
        "Nhập ngày hết hạn mới: "
    ).strip()

    data = inventory[index].split("-")

    data[-1] = new_expiry

    inventory[index] = "-".join(data)

    print(
        f"\nThành công: Đã cập nhật ngày hết hạn cho túi máu {bag_id}!"
    )


def remove_blood_bag(inventory):
    """
    Xuất hoặc hủy túi máu.
    """
    print("\n--- XUẤT / HỦY TÚI MÁU ---")

    bag_id = input(
        "Nhập mã túi máu cần xuất/hủy: "
    ).strip().upper()

    if bag_id == "":
        print("\nLỗi: Mã túi máu không được để trống!")
        return

    index = find_blood_bag_index(inventory, bag_id)

    if index == -1:
        print(f"\nLỗi: Không tìm thấy túi máu {bag_id} trong kho!")
        return

    inventory.pop(index)

    print(f"\nThành công: Đã xuất túi máu {bag_id} khỏi kho!")


while True:
    print("\n=== HỆ THỐNG QUẢN LÝ KHO MÁU RIKKEI ===")
    print("1. Xem danh sách túi máu trong kho")
    print("2. Nhập túi máu mới")
    print("3. Gia hạn / Sửa ngày hết hạn")
    print("4. Xuất / Hủy túi máu")
    print("5. Thoát chương trình")
    print("========================================")

    choice = input("Chọn chức năng (1-5): ").strip()

    match choice:
        case "1":
            display_inventory(blood_inventory)

        case "2":
            add_blood_bag(blood_inventory)

        case "3":
            update_expiry(blood_inventory)

        case "4":
            remove_blood_bag(blood_inventory)

        case "5":
            print("Cảm ơn bác sĩ đã sử dụng hệ thống. Hẹn gặp lại!")
            break

        case _:
            print(
                "Lựa chọn không hợp lệ, vui lòng nhập số từ 1-5!"
            )