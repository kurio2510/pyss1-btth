# gọi thư viện
import random

ten = input("Nhập tên bệnh nhân: ")
gioi_tinh = input("Nhập giới tính: ")
nam_sinh = int(input("Nhập năm sinh: "))
dien_thoai = input("Nhập số điện thoại: ")
email = input("Nhập email: ")
trieu_chung = input("Nhập triệu chứng ban đầu: ")
chi_phi = float(input("Nhập chi phí khám: "))

# tạo mã bệnh nhân năm sinh + 3 số random
ma_bn = "BN" + str(nam_sinh) + str(random.randint(100, 999))
print("\n--- THẺ BỆNH NHÂN ---")
print("Mã BN      :", ma_bn)

print("\nTên        :", ten, type(ten))
print("Giới tính  :", gioi_tinh, type(gioi_tinh))
print("Năm sinh   :", nam_sinh, type(nam_sinh))
print("Điện thoại :", dien_thoai, type(dien_thoai))
print("Email      :", email, type(email))
print("Triệu chứng:", trieu_chung, type(trieu_chung))
print("Chi phí    :", chi_phi, type(chi_phi))