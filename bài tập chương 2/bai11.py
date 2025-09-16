
length = float(input("Nhập chiều dài mảnh đất (m): "))
width = float(input("Nhập chiều rộng mảnh đất (m): "))

area_m2 = length * width
area_acres = area_m2 / 43560

print(f"Diện tích mảnh đất là: {area_acres:.4f} mẫu Anh")