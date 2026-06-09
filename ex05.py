er_patients = [
    "ER01|Nguyen Van Quan|HR:115|TEMP:39.5",
    "ER02|Tran Thi Binh|HR:80|TEMP:37.0",
    "ER03|Le Van Cuong|HR:130|TEMP:38.2"
]


def display_menu():
    """Hiển thị menu chính."""
    print("\n===== HỆ THỐNG QUẢN LÝ CẤP CỨU RIKKEI ER =====")
    print("1. Bảng theo dõi bệnh nhân")
    print("2. Tiếp nhận ca cấp cứu mới")
    print("3. Cập nhật lại sinh hiệu")
    print("4. BÁO ĐỘNG ĐỎ Lọc bệnh nhân nguy kịch")
    print("5. Xuất viện / Chuyển khoa")
    print("6. Thoát chương trình")
    print("=================================================")


def split_patient_record(record):
    """Tách chuỗi bệnh nhân thành list."""
    return record.split("|")


def find_patient_index(patients, er_id):
    """Tìm vị trí bệnh nhân theo mã ER. Không tìm thấy trả về -1."""
    er_id = er_id.strip().upper()

    for i in range(len(patients)):
        if patients[i].startswith(er_id + "|"):
            return i

    return -1


def extract_vital_value(vital_string):
    """Lấy phần số từ chuỗi sinh hiệu như HR:115 hoặc TEMP:39.5."""
    parts = vital_string.split(":")
    return float(parts[1])


def is_valid_number(value):
    """Kiểm tra chuỗi có phải số hợp lệ hay không."""
    value = value.strip()

    if value.count(".") > 1:
        return False

    return value.replace(".", "").isdigit()


def input_heart_rate(message):
    """Nhập và kiểm tra nhịp tim."""
    while True:
        hr = input(message).strip()

        if not is_valid_number(hr):
            print("Sinh hiệu không hợp lệ, vui lòng nhập số lớn hơn 0!")
            continue

        hr_value = float(hr)

        if hr_value <= 0:
            print("Sinh hiệu không hợp lệ, vui lòng nhập số lớn hơn 0!")
            continue

        return hr


def input_temperature(message):
    """Nhập và kiểm tra nhiệt độ."""
    while True:
        temp = input(message).strip()

        if not is_valid_number(temp):
            print("Sinh hiệu không hợp lệ, vui lòng nhập số lớn hơn hoặc bằng 36.5!")
            continue

        temp_value = float(temp)

        if temp_value < 36.5:
            print("Sinh hiệu không hợp lệ, vui lòng nhập số lớn hơn hoặc bằng 36.5!")
            continue

        return temp


def display_dashboard(patients):
    """Hiển thị bảng theo dõi bệnh nhân cấp cứu."""
    if len(patients) == 0:
        print("Khoa cấp cứu hiện đang trống.")
        return

    print("\n--- BẢNG THEO DÕI CA CẤP CỨU ------------------------------------")

    for i in range(len(patients)):
        patient = split_patient_record(patients[i])

        er_id = patient[0]
        name = patient[1]
        hr = extract_vital_value(patient[2])
        temp = extract_vital_value(patient[3])

        print(
            f"{i + 1}. [{er_id}] {name:<16} | "
            f"Nhịp tim: {int(hr)} bpm | "
            f"Nhiệt độ: {temp:.1f} °C"
        )

    print("-----------------------------------------------------------------")


def admit_patient(patients):
    """Tiếp nhận ca cấp cứu mới."""
    print("\n--- TIẾP NHẬN CA CẤP CỨU MỚI ---")

    er_id = input("Nhập mã ER: ").strip().upper()

    if len(er_id) == 0:
        print("Mã ER không được để trống!")
        return

    if find_patient_index(patients, er_id) != -1:
        print("Mã ca cấp cứu đã tồn tại!")
        return

    name = input("Nhập tên bệnh nhân: ").strip().title()

    if len(name) == 0:
        print("Tên bệnh nhân không được để trống!")
        return

    hr = input_heart_rate("Nhập nhịp tim HR: ")
    temp = input_temperature("Nhập nhiệt độ TEMP: ")

    new_record = "|".join([er_id, name, "HR:" + hr, "TEMP:" + temp])
    patients.append(new_record)

    print("\nTiếp nhận ca cấp cứu mới thành công!")


def update_vitals(patients):
    """Cập nhật nhịp tim hoặc nhiệt độ cho bệnh nhân."""
    print("\n--- CẬP NHẬT LẠI SINH HIỆU ---")

    er_id = input("Nhập mã ER cần cập nhật: ").strip().upper()

    if len(er_id) == 0:
        print("Mã ER không được để trống!")
        return

    index = find_patient_index(patients, er_id)

    if index == -1:
        print("Không tìm thấy bệnh nhân. Vui lòng kiểm tra lại mã ER!")
        return

    patient = split_patient_record(patients[index])

    print(f"Tìm thấy bệnh nhân: {patient[1]}")
    print(f"Sinh hiệu hiện tại: {patient[2]} | {patient[3]}")
    print("Bạn muốn cập nhật:")
    print("1. Nhịp tim HR")
    print("2. Nhiệt độ TEMP")

    choice = input("Chọn loại sinh hiệu: ").strip()

    if choice == "1":
        new_hr = input_heart_rate("Nhập nhịp tim mới: ")
        patient[2] = "HR:" + new_hr
        patients[index] = "|".join(patient)
        print("\nCập nhật nhịp tim thành công!")

    elif choice == "2":
        new_temp = input_temperature("Nhập nhiệt độ mới: ")
        patient[3] = "TEMP:" + new_temp
        patients[index] = "|".join(patient)
        print("\nCập nhật nhiệt độ thành công!")

    else:
        print("\nLựa chọn không hợp lệ. Vui lòng chọn 1 hoặc 2!")


def trigger_red_alert(patients):
    """Lọc danh sách bệnh nhân nguy kịch."""
    if len(patients) == 0:
        print("Khoa cấp cứu hiện đang trống.")
        return

    critical_count = 0

    print("\n!!! BÁO ĐỘNG ĐỎ - DANH SÁCH BỆNH NHÂN NGUY KỊCH !!!")

    for patient_record in patients:
        patient = split_patient_record(patient_record)

        er_id = patient[0]
        name = patient[1]
        hr = extract_vital_value(patient[2])
        temp = extract_vital_value(patient[3])

        if hr > 100 or temp >= 39.0:
            critical_count += 1
            print(
                f"{critical_count}. [{er_id}] {name:<16} | "
                f"HR: {int(hr)} bpm | "
                f"TEMP: {temp:.1f} °C | "
                f"CẦN XỬ LÝ KHẨN CẤP"
            )

    if critical_count == 0:
        print("--- KIỂM TRA BÁO ĐỘNG ĐỎ ---")
        print("Không có bệnh nhân nguy kịch tại thời điểm hiện tại.")
    else:
        print("-----------------------------------------------------")
        print(f"Tổng số ca nguy kịch: {critical_count}")


def discharge_patient(patients):
    """Xóa hồ sơ bệnh nhân khi xuất viện hoặc chuyển khoa."""
    print("\n--- XUẤT VIỆN / CHUYỂN KHOA ---")

    er_id = input("Nhập mã ER cần xóa khỏi hệ thống: ").strip().upper()

    if len(er_id) == 0:
        print("Mã ER không được để trống!")
        return

    index = find_patient_index(patients, er_id)

    if index == -1:
        print("Không tìm thấy bệnh nhân. Vui lòng kiểm tra lại mã ER!")
        return

    patient = split_patient_record(patients[index])
    patient_name = patient[1]

    patients.pop(index)

    print(f"Đã chuyển khoa thành công cho bệnh nhân {patient_name}!")


def main():
    """Hàm chính chạy chương trình."""
    while True:
        display_menu()

        choice = input("Chọn chức năng (1-6): ").strip()

        if choice == "1":
            display_dashboard(er_patients)

        elif choice == "2":
            admit_patient(er_patients)

        elif choice == "3":
            update_vitals(er_patients)

        elif choice == "4":
            trigger_red_alert(er_patients)

        elif choice == "5":
            discharge_patient(er_patients)

        elif choice == "6":
            print("Kết thúc ca trực. Cảm ơn bác sĩ đã sử dụng hệ thống!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-6!")


main()