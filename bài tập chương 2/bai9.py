
import math

a = float(input("Nhập cạnh tam giác đều a: "))
h = float(input("Nhập chiều cao hình trụ: "))

S = (a**2 * math.sqrt(3)) / 4
V = S * h

print(f"Thể tích hình trụ có đáy là tam giác đều: {V:.2f}")