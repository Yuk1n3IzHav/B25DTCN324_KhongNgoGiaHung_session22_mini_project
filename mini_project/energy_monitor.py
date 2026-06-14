import logging


def find_device_by_id(devices, device_id):
    """
    Tìm thiết bị theo mã ID.
    """
    for device in devices:
        if device["id"] == device_id:
            return device
    return None


def input_non_negative_number(message):
    """
    Nhập số >= 0.
    """
    while True:
        try:
            value = float(input(message))

            if value < 0:
                print("[Lỗi] Giá trị phải >= 0. Vui lòng nhập lại!")
                continue

            return value

        except ValueError:
            print("[Lỗi] Dữ liệu không hợp lệ. Vui lòng nhập số!")


def show_devices(devices):
    """
    Hiển thị danh sách thiết bị.
    Không trả về giá trị.
    """
    print("\n── DANH SÁCH THIẾT BỊ GIÁM SÁT ──")

    if not devices:
        print("Hệ thống hiện chưa có thiết bị giám sát nào!")
        return

    print(
        f"{'MÃ TB':<8}|"
        f"{'VỊ TRÍ PHÂN XƯỞNG':<25}|"
        f"{'CHỈ SỐ CŨ':<15}|"
        f"{'CHỈ SỐ MỚI':<15}|"
        f"{'TRẠNG THÁI':<15}"
    )

    print("-" * 85)

    for device in devices:
        print(
            f"{device['id']:<8}|"
            f"{device['location']:<25}|"
            f"{device['old_index']:<15}|"
            f"{device['new_index']:<15}|"
            f"{device['status']:<15}"
        )


def update_indices(devices):
    """
    Cập nhật chỉ số điện.
    """

    print("\n── CẬP NHẬT CHỈ SỐ ĐIỆN ──")

    device_id = input("Nhập mã thiết bị: ").strip()

    device = find_device_by_id(devices, device_id)

    if device is None:
        print("[Lỗi] (ERR-E01): Mã thiết bị này không tồn tại trong danh sách hệ thống")
        return

    old_index = input_non_negative_number("Nhập chỉ số cũ: ")

    while True:
        new_index = input_non_negative_number("Nhập chỉ số mới: ")

        if new_index < old_index:
            print("[Lỗi] (ERR-E02): Chỉ số mới không được nhỏ hơn chỉ số cũ")
            continue

        break

    device["old_index"] = old_index
    device["new_index"] = new_index

    print(
        f"[Thành công]: Thiết bị {device_id} đã được cập nhật số liệu mới"
    )


def activate_overload_warning(devices):
    """
    Kích hoạt trạng thái cảnh báo quá tải.
    """

    print("\n── KÍCH HOẠT TRẠNG THÁI CẢNH BÁO ──")

    device_id = input("Nhập mã thiết bị cần duyệt: ").strip()

    device = find_device_by_id(devices, device_id)

    if device is None:
        print("[Lỗi] (ERR-E01): Không tìm thấy mã thiết bị")
        return

    if device["status"].lower() == "overload":
        print(
            "[Lỗi] (ERR-E04): Thao tác bị hủy! Thiết bị này đã được kích hoạt trạng thái OVERLOAD từ trước!"
        )
        return

    consumption = device["new_index"] - device["old_index"]

    print(
        f"Tìm thấy thiết bị tại: {device['location']} "
        f"(Lượng tiêu thụ: {consumption:.0f} kWh)"
    )

    if consumption > 5000:
        device["status"] = "Overload"

        logging.warning(
            f"[Cảnh báo]: Thiết bị {device_id} đã vượt ngưỡng tiêu thụ an toàn "
            f"({consumption:.0f} kWh)"
        )

        print(
            f"[Thành công]: Thiết bị {device_id} đã được kích hoạt trạng thái OVERLOAD!"
        )
    else:
        print(
            f"Thiết bị {device_id} chưa vượt ngưỡng 5,000 kWh."
        )


def calculate_energy_financials(devices):
    """
    Hàm tính toán tài chính.

    Return:
        (
            total_consumption,
            discount_percent,
            final_cost
        )
    """

    total_consumption = sum(
        device["new_index"] - device["old_index"]
        for device in devices
    )

    base_price = 3000

    total_cost = total_consumption * base_price

    discount_percent = 3 if total_consumption >= 50000 else 0

    final_cost = total_cost * (1 - discount_percent / 100)

    return (
        total_consumption,
        discount_percent,
        final_cost
    )


def show_financial_report(devices):
    """
    Hiển thị báo cáo tài chính.
    """

    total_kwh, discount, final_cost = calculate_energy_financials(devices)

    print("\n── BÁO CÁO TÀI CHÍNH NĂNG LƯỢNG ──")
    print(f"+ Tổng lượng điện tiêu thụ thực tế: {total_kwh:,.0f} kWh")
    print(f"+ Tỷ lệ chiết khấu áp dụng từ nhà nước: {discount}%")
    print(
        f"+ Tổng chi phí năng lượng phải trả sau chiết khấu: "
        f"{final_cost:,.0f} VND"
    )


def print_menu():
    """
    Hiển thị menu.
    """

    print("\nSMART ENERGY MONITOR - PHÒNG CƠ ĐIỆN")
    print("1. Xem danh sách thiết bị giám sát")
    print("2. Cập nhật chỉ số điện tiêu thụ (Check-in)")
    print("3. Kích hoạt trạng thái cảnh báo quá tải")
    print("4. Tính tổng lượng điện & Chi phí năng lượng")
    print("5. Thoát chương trình")


def main():
    """
    Hàm điều phối chính.
    """

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )

    devices = [
        {
            "id": "M01",
            "location": "Mechanical Shop A",
            "old_index": 1200,
            "new_index": 4500,
            "status": "Normal"
        },
        {
            "id": "M02",
            "location": "Assembly Line B",
            "old_index": 2300,
            "new_index": 8500,
            "status": "Overload"
        }
    ]

    while True:

        print_menu()

        try:
            choice = int(
                input("\nMời chọn chức năng (1-5): ")
            )

        except ValueError:
            print("[Lỗi] Vui lòng nhập số từ 1 đến 5!")
            continue

        if choice == 1:
            show_devices(devices)

        elif choice == 2:
            update_indices(devices)

        elif choice == 3:
            activate_overload_warning(devices)

        elif choice == 4:
            show_financial_report(devices)

        elif choice == 5:
            print("\nCảm ơn bạn đã sử dụng phần mềm Smart Energy Monitor!")
            print("[Chương trình kết thúc]")
            break

        else:
            print("[Lỗi] Lựa chọn không hợp lệ!")
            
if __name__ == "__main__":
    main()
