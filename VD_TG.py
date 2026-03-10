# Bài tập
"""
Time: 07/03/2026
Author: Nguyễn Vũ Đảm  
"""
# BT
""" 
Nhập 3 điểm trên trục toạ độ OXY
1. Xác định xem 3 điểm có tạo thành tam giác hay không?
2. Nếu có, hãy xác định loại tam giác đó (đều, cân, vuông, thường).
3. Tính chu vi và diện tích của tam giác đó.
"""
# Bài làm
import math

# Nhập 3 điểm
xA = float(input("Nhập hoành độ của điểm xA: "))
yA = float(input("Nhập tung độ của điểm yA: "))
xB = float(input("Nhập hoành độ của điểm xB: "))
yB = float(input("Nhập tung độ của điểm yB: "))
xC = float(input("Nhập hoành độ của điểm xC: "))
yC = float(input("Nhập tung độ của điểm yC: "))

# Tính độ dài các cạnh

ab = math.sqrt((xB - xA) ** 2 + (yB - yA) ** 2)
ac = math.sqrt((xC - xA) ** 2 + (yC - yA) ** 2)
bc = math.sqrt((xC - xB) ** 2 + (yC - yB) ** 2)

# Kiểm tra xem 3 điểm có tạo thành tam giác hay không
if ab + ac > bc and ab + bc > ac and ac + bc > ab:
    print("3 điểm tạo thành một tam giác.")
    
    # Xác định loại tam giác
    if ab == ac == bc:
        print("Tam giác đều.")
    elif ab == ac or ab == bc or ac == bc:
        print("Tam giác cân.")
    elif ab**2 + ac**2 == bc**2 or ab**2 + bc**2 == ac**2 or ac**2 + bc**2 == ab**2:
        print("Tam giác vuông.")
    else:
        print("Tam giác thường.")
    
    # Tính chu vi
    CV = ab + ac + bc
    print("Chu vi của tam giác: ", CV)
    
    # Tính diện tích sử dụng công thức Heron
    p = CV / 2
    S = math.sqrt(p * (p - ab) * (p - ac) * (p - bc))
    print("Diện tích của tam giác: ", S)
else:
    print("3 điểm không tạo thành một tam giác.")