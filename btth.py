raw_input = "   nGuyen vaN aN  ;  2004   "

while True:
    print("\n===== HỆ THỐNG XỬ LÝ THÀNH VIÊN =====")
    print("1. Hiển thị chuỗi dữ liệu gốc")
    print("2. Chuẩn hóa Họ tên và tính Tuổi")
    print("3. Tạo Mã ID và Email tự động")
    print("4. Thoát chương trình")
    print("=====================================")

    choice = input("Nhập lựa chọn của bạn (1-4): ")

    if choice == "1":
        print("\nDữ liệu gốc:")
        print(raw_input)

    elif choice == "2":
        data = raw_input.split(";")

        full_name = data[0].strip().title()
        birth_year = data[1].strip()

        age = 2026 - int(birth_year)

        print("\n===== THÔNG TIN THÀNH VIÊN =====")
        print(f"Họ tên   : {full_name}")
        print(f"Năm sinh : {birth_year}")
        print(f"Tuổi     : {age}")

    elif choice == "3":
        data = raw_input.split(";")

        full_name = data[0].strip().title()
        birth_year = data[1].strip()

        name_parts = full_name.split()

        last_name = name_parts[0]
        middle_name = name_parts[1]
        first_name = name_parts[2]

        email = (
            last_name[0]
            + middle_name[0]
            + first_name
        ).lower() + "@company.com"

        member_id = first_name.upper() + birth_year[-2:]

        print("\n===================================")
        print(f"{'THẺ THÀNH VIÊN':^35}")
        print("===================================")
        print(f"{'Họ tên:':15}{full_name}")
        print(f"{'Mã ID:':15}{member_id}")
        print(f"{'Email:':15}{email}")
        print("===================================")

    elif choice == "4":
        print("\nTạm biệt!")
        break

    else:
        print("\nLựa chọn không hợp lệ, vui lòng nhập lại!")