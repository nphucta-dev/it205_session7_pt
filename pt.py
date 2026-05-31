"""
Input:

Chuỗi thô raw_data (kiểu str)
Người dùng nhập: lựa chọn menu (str → validate), mã ID tìm kiếm (str)
Output:

Chuỗi gốc in ra console
Bảng báo cáo chuẩn hóa (f-string căn lề)
Thông tin nhân viên hoặc thông báo không tìm thấy

Thành phần                  Kỹ thuật
Vòng lặp menu               while True
Rẽ nhánh                    match case
Tách dữ liệu                str.split() trong vòng for
Chuẩn hóa chuỗi             .strip(), .upper(), .title(), .replace()
Kiểm tra SĐT                .isdigit() sau khi xóa -
Che số                      "******" + phone[6:]
Tìm kiếm                    for + if so sánh chuỗi
Validatemenutry             /except ValueError

"""


raw_data = " eMP-001; nguyen van a ;0987654321;sale | Emp-002; Tran Thi B; 0912-345-678 ; mkt | EMP-003 ; le van C ; 0988abc123 ; IT "
 
# ──────────────────────────────────────────
# VÒNG LẶP CHÍNH — MENU CHƯƠNG TRÌNH
# ──────────────────────────────────────────
while True:
 
    # In menu ra màn hình
    print("\n===== HỆ THỐNG QUẢN LÝ NHÂN SỰ =====")
    print("1. Hiển thị chuỗi dữ liệu gốc")
    print("2. Chuẩn hóa dữ liệu và in báo cáo")
    print("3. Tìm kiếm nhân viên theo mã ID")
    print("4. Thoát chương trình")
    print("======================================")
 
    user_input = input("Nhập lựa chọn của bạn: ")
 
    # ── Validate: chỉ chấp nhận số nguyên ──
    try:
        choice = int(user_input)
    except ValueError:
        print("\n⚠  Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue  # Quay lại đầu vòng lặp, hiển thị menu
 
    # ══════════════════════════════════════════════════════
    # MATCH CASE — XỬ LÝ LỰA CHỌN MENU (Python 3.10+)
    # ══════════════════════════════════════════════════════
    match choice:
 
        # ── CASE 1: HIỂN THỊ DỮ LIỆU GỐC ──
        case 1:
            print("\n--- Chuỗi dữ liệu gốc ---")
            print(raw_data)
 
        # ── CASE 2: CHUẨN HÓA DỮ LIỆU & IN BÁO CÁO ──
        case 2:
 
            # In tiêu đề bảng (căn lề bằng f-string)
            print("\n" + "=" * 65)
            print(f"{'MÃ NV':<12} {'HỌ TÊN':<20} {'SỐ ĐIỆN THOẠI':<18} {'PHÒNG BAN':<10}")
            print("=" * 65)
 
            # Tách từng nhân viên theo dấu "|"
            employee_list = raw_data.split("|")
 
            for record in employee_list:
 
                # Tách từng trường theo dấu ";"
                fields = record.split(";")
 
                # Bỏ qua record rỗng hoặc không đủ 4 trường
                if len(fields) != 4:
                    continue
 
                # ID: xóa khoảng trắng → viết hoa toàn bộ
                emp_id = fields[0].strip().upper()
 
                # Họ tên: xóa khoảng trắng → viết hoa chữ cái đầu mỗi từ
                emp_name = fields[1].strip().title()
 
                # Phòng ban: xóa khoảng trắng → viết hoa toàn bộ
                emp_dept = fields[3].strip().upper()
 
                # Số điện thoại: xóa khoảng trắng → xóa dấu "-"
                phone_raw = fields[2].strip().replace("-", "")
 
                # Kiểm tra hợp lệ: sau khi xóa "-" phải toàn là chữ số
                if phone_raw.isdigit():
                    # Hợp lệ → che 6 số đầu bằng "******"
                    emp_phone = "******" + phone_raw[6:]
                else:
                    # Chứa ký tự không phải số → không hợp lệ
                    emp_phone = "Invalid Format"
 
                # In hàng dữ liệu căn lề bằng f-string
                print(f"{emp_id:<12} {emp_name:<20} {emp_phone:<18} {emp_dept:<10}")
 
            print("=" * 65)
 
        # ── CASE 3: TÌM KIẾM NHÂN VIÊN THEO MÃ ID ──
        case 3:
 
            # Nhận mã tìm kiếm từ người dùng
            search_input = input("\nNhập mã nhân viên cần tìm: ")
 
            # Chuẩn hóa đầu vào: xóa khoảng trắng thừa → viết hoa
            search_key = search_input.strip().upper()
 
            found = False  # Cờ kiểm tra tìm thấy hay chưa
 
            # Duyệt qua từng nhân viên trong dữ liệu gốc
            for record in raw_data.split("|"):
 
                fields = record.split(";")

                if len(fields) != 4:
                    continue
 
                emp_id = fields[0].strip().upper()
 
                if emp_id == search_key:
 
                    emp_name  = fields[1].strip().title()
                    emp_dept  = fields[3].strip().upper()
                    phone_raw = fields[2].strip().replace("-", "")
 
                    if phone_raw.isdigit():
                        emp_phone = "******" + phone_raw[6:]
                    else:
                        emp_phone = "Invalid Format"
 
                    print("\n--- Thông tin nhân viên ---")
                    print(f"  Mã NV      : {emp_id}")
                    print(f"  Họ tên     : {emp_name}")
                    print(f"  Điện thoại : {emp_phone}")
                    print(f"  Phòng ban  : {emp_dept}")
 
                    found = True
                    break 
 
            if not found:
                print("\n  Không tìm thấy nhân viên")
 
        case 4:
            print("\nThoát chương trình. Tạm biệt!")
            break 
        case _:
            print("\n  Lựa chọn không hợp lệ, vui lòng nhập lại!")