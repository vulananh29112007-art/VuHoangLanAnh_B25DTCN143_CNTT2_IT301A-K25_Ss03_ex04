def make_staff():
    # Hàm có sẵn: trả về bản sao danh sách 5 nhân viên mẫu
    return [
        ["NV01", "Nguyễn Hải", 120],
        ["NV02", "Trần Mai", 95],
        ["NV03", "Lê Phong", 150],
        ["NV04", "Phạm Quỳnh", 95],
        ["NV05", "Đỗ Khoa", 60],
    ]


def format_employee(employee):
    # Định dạng 1 dòng thông tin nhân viên để in ra màn hình
    code = employee[0]
    name = employee[1]
    sales = employee[2]
    return f"{code} | {name} | {sales} triệu"


def sort_by_sales(staff_list):
    # Trả về danh sách mới xếp hạng doanh số giảm dần (giữ nguyên bảng gốc)
    return sorted(staff_list, key=lambda employee: employee[2], reverse=True)


def find_employee(staff_list, employee_code):
    # Tìm vị trí (index) của nhân viên theo mã; không thấy trả về None
    target_code = employee_code.strip().upper()
    for index in range(len(staff_list)):
        if staff_list[index][0].upper() == target_code:
            return index
    return None


def add_sales(staff_list, employee_code, extra_sales):
    # Cộng doanh số mới cho nhân viên; trả về chuỗi thông báo kết quả
    index = find_employee(staff_list, employee_code)
    if index is None:
        return f"Không có nhân viên {employee_code.strip()}."

    staff_list[index][2] += extra_sales
    current_code = staff_list[index][0]
    new_sales = staff_list[index][2]
    return f"Đã cập nhật doanh số cho {current_code} ({new_sales} triệu)."


def remove_employee(staff_list, employee_code):
    # Xóa nhân viên nghỉ việc khỏi danh sách; trả về chuỗi thông báo kết quả
    index = find_employee(staff_list, employee_code)
    if index is None:
        return f"Không có nhân viên {employee_code.strip()}."

    removed_employee = staff_list.pop(index)
    return f"Đã xóa nhân viên {removed_employee[0]} - {removed_employee[1]}."


def best_and_worst(staff_list):
    # Tìm người cao nhất và thấp nhất trong 1 vòng lặp duy nhất (O(n))
    if len(staff_list) == 0:
        return None, None

    best_employee = staff_list[0]
    worst_employee = staff_list[0]

    for employee in staff_list:
        if employee[2] > best_employee[2]:
            best_employee = employee
        if employee[2] < worst_employee[2]:
            worst_employee = employee

    return best_employee, worst_employee


def count_kpi(staff_list, kpi_target):
    # Đếm số nhân viên có doanh số >= ngưỡng KPI
    passed_count = 0
    for employee in staff_list:
        if employee[2] >= kpi_target:
            passed_count += 1
    return passed_count


def average_sales(staff_list):
    # Tính doanh số trung bình của cả cửa hàng
    if len(staff_list) == 0:
        return 0.0

    total_sales = 0
    for employee in staff_list:
        total_sales += employee[2]
    return total_sales / len(staff_list)