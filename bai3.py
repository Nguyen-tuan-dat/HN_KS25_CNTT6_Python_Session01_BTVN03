# Phân tích
# dữ liệu input là full_name, medical_record_code, disease_department cả 3 có kiểu dữ liệu là string
# output hiển thị dữ liệu theo mẫu: Bệnh nhân: [Họ tên] - Mã BA: [Mã bệnh án] - Chuyển tới: [Khoa/Phòng khám]
# Giải pháp
# sử dụng input để nhập vào thông tin bệnh nhân sau đó sử dụng print để hiển thị dữ liệu
# Thiết kế mã giả 
# Bắt đầu 
#   Tiêu đề nhập thông tin
#   Nhập họ tên bệnh nhân
#   Nhập mã bệnh án
#   Nhập khoa/phòng khám
#   Hiển thị tiêu đề phiếu thông tin
#   Hiển thị thông tin theo mẫu: Bệnh nhân: [Họ tên] - Mã BA: [Mã bệnh án] - Chuyển tới: [Khoa/Phòng khám]
# Kết thúc

print("--- NHẬP THÔNG TIN BỆNH NHÂN ---")
full_name = input("Họ và tên bệnh nhân: ")
medical_record_code = input("Mã bệnh án: ")
disease_department = input("Khoa/Phòng khám chỉ định: ")

print("--- PHIẾU KHÁM BỆNH ĐIỆN TỬ ---")
print(f"Bệnh nhân: {full_name} - Mã BA: {medical_record_code} - Chuyển tới: {disease_department}")