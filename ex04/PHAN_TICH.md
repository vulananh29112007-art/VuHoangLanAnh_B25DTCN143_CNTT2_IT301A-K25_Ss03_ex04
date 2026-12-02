# Phân tích & Thiết kế: TGDĐ Sales Board CLI

## 1. Phân tích Input / Output & Các bẫy dữ liệu

| Chức năng | Input | Output (Trường hợp thường) | Output (Các bẫy dữ liệu) |
| :--- | :--- | :--- | :--- |
| **1. Xem bảng** | Lựa chọn menu phụ (`"1"` hoặc `"2"`) | In danh sách theo thứ tự gốc (`1`) hoặc xếp hạng doanh số giảm dần (`2`) | - **Bẫy 1 (Bằng nhau):** Giữ nguyên thứ tự xuất hiện trong bảng gốc (`NV02` trước `NV04`).<br>- **Bẫy 3 (Bảng rỗng):** In `"Chưa có nhân viên nào."`<br>- **Bẫy 4 (Menu sai):** In `"Lựa chọn không hợp lệ."` |
| **2. Cập nhật** | Menu phụ (`"1"` cộng doanh số, `"2"` xóa), mã NV, số tiền cộng thêm | Cập nhật doanh số hoặc xóa NV khỏi danh sách và thông báo thành công | - **Bẫy 2 (Sai mã/số):** Mã không tồn tại in `"Không có nhân viên <MÃ>."`; số tiền không phải số nguyên dương in thông báo lỗi chuẩn và giữ nguyên bảng. |
| **3. Cao & Thấp nhất** | Danh sách `staff` | In 2 dòng:<br>`Cao nhất: ...`<br>`Thấp nhất: ...` | - **Bẫy 1 (Bằng nhau):** Lấy người đứng trước trong bảng gốc.<br>- **Bẫy 3 (Bảng rỗng):** In `"Chưa có nhân viên nào."` |
| **4. Thống kê** | Menu phụ (`"1"` đếm đạt KPI, `"2"` tính trung bình), ngưỡng KPI (`1`) | - `1`: `"Đạt KPI <X> triệu: <k>/<n> nhân viên."`<br>- `2`: `"Doanh số trung bình: <tb> triệu."` (dấu phẩy, 1 số thập phân) | - **Bẫy 2 (KPI sai):** Không phải số nguyên dương $\rightarrow$ báo lỗi, giữ nguyên.<br>- **Bẫy 3 (Bảng rỗng):** In `"Chưa có nhân viên nào."` (không thực hiện phép chia cho 0). |
| **5. Thoát** | Lựa chọn `"5"` | In `"Đã chốt bảng doanh số. Tạm biệt!"` và kết thúc vòng lặp | - **Bẫy 4 (Menu chính sai):** In `"Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."` |

### Luồng chương trình (Mã giả `main.py`)
```text
KHỞI TẠO staff = make_staff()
LẶP VÔ TẬN:
    IN menu chính (1 đến 5)
    NHẬP choice
    NẾU choice == "1":
        NHẬP sub_choice ("1": gốc, "2": xếp hạng)
        KIỂM TRA hợp lệ -> NẾU staff rỗng IN "Chưa có nhân viên nào." -> NGƯỢC LẠI IN danh sách
    NẾU choice == "2":
        NHẬP sub_choice ("1": cộng doanh số, "2": xóa NV)
        KIỂM TRA mã NV và số nguyên dương -> CẬP NHẬT staff hoặc IN thông báo lỗi
    NẾU choice == "3":
        NẾU staff rỗng IN "Chưa có nhân viên nào."
        NGƯỢC LẠI gọi best_and_worst(staff) và IN kết quả
    NẾU choice == "4":
        NHẬP sub_choice ("1": KPI, "2": trung bình)
        NẾU staff rỗng IN "Chưa có nhân viên nào." -> NGƯỢC LẠI tính toán và IN kết quả
    NẾU choice == "5":
        IN "Đã chốt bảng doanh số. Tạm biệt!" và THOÁT vòng lặp
    NGƯỢC LẠI:
        IN "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."