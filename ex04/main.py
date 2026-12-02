from doanh_so import (
    add_sales,
    average_sales,
    best_and_worst,
    count_kpi,
    format_employee,
    make_staff,
    remove_employee,
    sort_by_sales,
)


def get_positive_integer(text):
    # Chuyển chuỗi nhập vào thành số nguyên dương; nếu sai trả về None
    cleaned_text = text.strip()
    if not cleaned_text.isdigit():
        return None

    number = int(cleaned_text)
    if number <= 0:
        return None
    return number


def show_board(staff_list):
    print("1. Theo thứ tự trong bảng  2. Xếp hạng doanh số")
    view_choice = input("Chọn cách xem: ").strip()

    if view_choice != "1" and view_choice != "2":
        print("Lựa chọn không hợp lệ.")
        return

    if len(staff_list) == 0:
        print("Chưa có nhân viên nào.")
        return

    if view_choice == "1":
        display_list = staff_list
    else:
        display_list = sort_by_sales(staff_list)

    for rank in range(len(display_list)):
        employee_info = format_employee(display_list[rank])
        print(f"{rank + 1}. {employee_info}")


def update_staff(staff_list):
    print("1. Cộng doanh số đơn mới  2. Xóa nhân viên nghỉ việc")
    action_choice = input("Chọn thao tác: ").strip()

    if action_choice != "1" and action_choice != "2":
        print("Lựa chọn không hợp lệ.")
        return

    employee_code = input("Nhập mã nhân viên: ").strip()

    if action_choice == "1":
        sales_input = input("Doanh số cộng thêm (triệu): ")
        extra_sales = get_positive_integer(sales_input)
        if extra_sales is None:
            print("Doanh số phải là số nguyên dương.")
            return

        message = add_sales(staff_list, employee_code, extra_sales)
        print(message)
    else:
        message = remove_employee(staff_list, employee_code)
        print(message)


def show_best_and_worst(staff_list):
    if len(staff_list) == 0:
        print("Chưa có nhân viên nào.")
        return

    best_employee, worst_employee = best_and_worst(staff_list)
    print(f"Cao nhất: {format_employee(best_employee)}")
    print(f"Thấp nhất: {format_employee(worst_employee)}")


def show_statistics(staff_list):
    print("1. Số nhân viên đạt KPI  2. Doanh số trung bình")
    stat_choice = input("Chọn thống kê: ").strip()

    if stat_choice != "1" and stat_choice != "2":
        print("Lựa chọn không hợp lệ.")
        return

    if stat_choice == "1":
        kpi_input = input("Ngưỡng KPI (triệu): ")
        kpi_target = get_positive_integer(kpi_input)
        if kpi_target is None:
            print("Ngưỡng KPI phải là số nguyên dương.")
            return

        if len(staff_list) == 0:
            print("Chưa có nhân viên nào.")
            return

        passed_count = count_kpi(staff_list, kpi_target)
        total_staff = len(staff_list)
        print(f"Đạt KPI {kpi_target} triệu: {passed_count}/{total_staff} nhân viên.")
    else:
        if len(staff_list) == 0:
            print("Chưa có nhân viên nào.")
            return

        avg_value = average_sales(staff_list)
        avg_text = f"{avg_value:.1f}".replace(".", ",")
        print(f"Doanh số trung bình: {avg_text} triệu.")


def main():
    staff_list = make_staff()

    while True:
        print("\n===== TGDĐ QUẬN 7 - DOANH SỐ THÁNG =====")
        print("1. Xem bảng doanh số")
        print("2. Cập nhật nhân viên")
        print("3. Cao nhất và thấp nhất")
        print("4. Thống kê")
        print("5. Thoát")

        menu_choice = input("Chọn chức năng (1-5): ").strip()

        if menu_choice == "1":
            show_board(staff_list)
        elif menu_choice == "2":
            update_staff(staff_list)
        elif menu_choice == "3":
            show_best_and_worst(staff_list)
        elif menu_choice == "4":
            show_statistics(staff_list)
        elif menu_choice == "5":
            print("Đã chốt bảng doanh số. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()