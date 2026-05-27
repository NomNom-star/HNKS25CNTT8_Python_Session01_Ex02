# Nguyên nhân gây lỗi: Chương trình chưa ép kiểu dữ liệu sang float

# sửa lỗi
print("--- HỆ THỐNG NHẬP CHỈ SỐ SINH TỒN ---")

name_patient = input("Nhập tên bệnh nhân : ")

# Ép kiểu sang float
weight = float(input("Nhập cân nặng bệnh nhân : "))

print("\n--- KIỂM TRA DỮ LIỆU LƯU TRỮ ---")
print("Bệnh nhân :", name_patient)
print("Cân nặng đã nhập :", weight)

print("CẢNH BÁO - Kiểu dữ liệu đang lưu là :", type(weight))