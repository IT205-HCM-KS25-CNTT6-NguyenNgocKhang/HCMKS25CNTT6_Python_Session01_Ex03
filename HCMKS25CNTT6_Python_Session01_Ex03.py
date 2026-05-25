'''
Phân tích và thiết kế giải pháp
    - Input/Output:
        Đầu vào: 
            + họ và tên bệnh nhân (str)
            + mã bệnh án (str)
            + khoa/phòng khám chỉ định (str)
        Đầu ra:
            + Bệnh nhân: [Họ tên] - Mã BA: [Mã bệnh án] - Chuyển tới: [Khoa/Phòng khám]
    - Giải pháp:
        + sử dụng input() để nhập dữ liệu
        + tạo các biến (name_patient, medical_code, department) để lưu dữ liệu
        + in phiếu khám bằng print()
    - Pseudocode:
        Bắt đầu chương trình
        In tiêu đề "HỆ THỐNG TIẾP NHẬN BỆNH ÁN"
        Nhập họ tên bệnh nhân -> name
        Nhập mã bệnh án -> medical_code
        Nhập khoa/phòng khám -> department

        In ra phiếu khám bệnh:
        "Bệnh nhân: [name] - Mã BA: [medical_code] - Chuyển tới: [department]"

        In thông báo xác nhận: "Tiếp nhận thành công!"
        Kết thúc chương trình
'''

# triển khai code
print("--- HỆ THỐNG TIẾP NHẬN BỆNH ÁN ---")
# nhập dữ liệu
name_patient = input("Nhập họ và tên bệnh nhân: ")
medical_code = input("Nhập mã bệnh án (VD: BN1234): ")
department = input("Nhập khoa/phòng khám chỉ định: ")

# xuất phiếu khám
print("\n--- PHIẾU KHÁM BỆNH ĐIỆN TỬ ---")
print(f"Bệnh nhân: {name_patient} - Mã BA: {medical_code} - Chuyển tới: {department}")