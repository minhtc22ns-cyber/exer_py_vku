
# Nhập dữ liệu
mass = float(input("Nhập khối lượng nước (gram): "))
delta_T = float(input("Nhập độ tăng nhiệt độ (°C): "))

# Tính năng lượng
C = 4.186  # nhiệt dung riêng của nước
Q = mass * C * delta_T  # năng lượng tính bằng Joules

# Đổi sang kWh
Q_kWh = Q * 2.777e-7

# Tính chi phí điện
cost = Q_kWh * 8.9  # đơn vị: cent

# Hiển thị kết quả
print(f"Năng lượng cần thiết: {Q:.2f} Joules")
print(f"Chi phí điện: {cost:.4f} cent")