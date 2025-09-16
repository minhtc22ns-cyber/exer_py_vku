import math

h = float(input("Nhập độ cao rơi (m): "))
g = 9.8  # gia tốc trọng trường

vf = math.sqrt(2 * g * h)
print(f"Vận tốc khi chạm đất: {vf:.2f} m/s")