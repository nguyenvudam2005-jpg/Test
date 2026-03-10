# VD_vl
"""
Time: 05/03/2026
Author: Nguyễn Vũ Đảm  
"""

# VD 1: Viết chương trình kiểm tra xem một số là chẵn hay lẻ.

n = int(input("Nhập một số n: "))
if n%2 == 0:
    print("Số chẵn")
else:
    print("Số lẻ")

#VD 2: Viết chương trình kiểm tra xem một số có phải là số nguyên dương hay không.

a = int(input("Nhập một số a: "))
if a > 0:
    print("Số nguyên dương")
else:
    print("Không phải số nguyên dương")

# VD 3: Viết chương trình kiểm tra xem một số có phải là số nguyên âm hay không.
b = int(input("Nhập một số b: "))
if b < 0:
    print("Số nguyên âm")
else:
    print("Không phải số nguyên âm")

# VD 4: Viết chương trình kiểm tra xem một số có phải là số nguyên tố hay không.

number = int(input("Nhập một số number: "))

is_prime = True

for i in range(2, number):

    if number % i == 0:

        is_prime = False

        break

if is_prime:

    print("Số là số nguyên tố")

else:

    print("Số không phải là số nguyên tố")
