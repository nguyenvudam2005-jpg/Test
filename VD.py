# Bài Tập
"""
Time: 05/03/2026
Author: Nguyễn Vũ Đảm  
"""
# VD 1:Lập chương trình giải phương trình bậc hai a**2 + bx + c = 0 khi có nghiệm kép, vô nghiệm, 2 nghiệm phân biệt.

import math
a = int(input("Nhập hệ số a: "))
b = int(input("Nhập hệ số b: "))
c = int(input("Nhập hệ số c: "))

delta = b**2 - 4*a*c

if delta > 0:
    x1 = (-b + math.sqrt(delta)) / (2*a)
    x2 = (-b - math.sqrt(delta)) / (2*a)
    print("Phương trình có 2 nghiệm phân biệt:  x1 = {0}, x2 = {1}".format(x1, x2))
elif delta == 0:
    x = -b / (2*a)
    print("Phương trình có nghiệm kép: x = {0}".format(x))
else:
    print("Phương trình vô nghiệm")


# VD 2:  Chọn một số dương bất kỳ. Nếu số đó là số chẵn  thì chia hết cho hai. Nếu số đó là số lẻ thì nhân với 3 rồi cộng 1. Lặp lại quá trình đó cho đến khi kết quả là 1. 

n = int(input("Nhập một số dương: "))
while n != 1:
    if n % 2 == 0:
        n = n // 2
    else:
        n = n * 3 + 1
    print(n)

# VD 3: Lập chương trình kiểm tra điểm số của một học sinh xếp loại xuất sẵc hay khá giỏi, khá trung bình ...

diem = float(input("Nhập điểm số của học sinh: "))
if diem < 0 or diem > 10:
    print("Điểm số không hợp lệ. Vui lòng nhập điểm từ 0 đến 10.")
else:
    if diem >= 9.0:
        print("Học sinh xếp loại xuất sắc") 
    elif diem >= 8.0:
        print("Học sinh xếp loại giỏi")
    elif diem >= 6.5:
        print("Học sinh xếp loại khá")
    elif diem >= 5.0:
        print("Học sinh xếp loại trung bình")
    else:
        print("Học sinh xếp loại yếu")


# VD 4: Cho một dãy số quá trình nhập số dừng lại khi số đưa vào là số 0. Tìm số lớn nhất trong dãy số.
so_max = float('-inf')  # Khởi tạo số lớn nhất với giá trị âm vô cực
while True:
    n = float(input("Nhập một số (nhập 0 để dừng): "))
    if n == 0:
        break
    if n > so_max:
        so_max = n
print("Số lớn nhất trong dãy số là: {0}".format(so_max))

