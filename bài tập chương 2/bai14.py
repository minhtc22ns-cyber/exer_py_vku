
import math

# Nhập dữ liệu
a = int(input("Nhập số nguyên a: "))
b = int(input("Nhập số nguyên b: "))

# Tính toán
tong = a + b
hieu = a - b
tich = a * b

# Kiểm tra chia cho 0
if b != 0:
    thuong = a / b
    phan_du = a % b
else:
    thuong = "Không thể chia cho 0"
    phan_du = "Không thể chia cho 0"

# Kiểm tra log10
if a > 0:
    log10_a = math.log10(a)
else:
    log10_a = "Không thể tính log10 với số không hoặc âm"

# Lũy thừa
mu = a ** b

# In kết quả
print(f"Tổng: {tong}")
print(f"Hiệu: {hieu}")
print(f"Tích: {tich}")
print(f"Thương: {thuong}")
print(f"Phần dư: {phan_du}")
print(f"log10(a): {log10_a}")
print(f"a^b: {mu}")