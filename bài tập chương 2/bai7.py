
import math

a = float(input("Nhập cạnh a: "))
b = float(input("Nhập cạnh b: "))
c = float(input("Nhập cạnh c: "))
A = float(input("Nhập góc A (độ): "))
B = float(input("Nhập góc B (độ): "))
C = float(input("Nhập góc C (độ): "))

# Đổi độ sang radian
A_rad = math.radians(A)
B_rad = math.radians(B)
C_rad = math.radians(C)

S1 = 0.5 * a * b * math.sin(C_rad)
S2 = 0.5 * a * c * math.sin(B_rad)
S3 = 0.5 * b * c * math.sin(A_rad)

print(f"Diện tích tam giác theo công thức lượng giác: {S1:.2f}, {S2:.2f}, {S3:.2f}")