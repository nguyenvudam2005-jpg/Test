# Bài tập for, while trong Python
"""
Time: 09/03/2026
Author: Nguyễn Vũ Đảm  
"""

# VD 1: 
"""
Để kiểm tra tất cả các số từ 1 - 100, chúng tôi sẽ sử dụng 1 vòng lặp. Tiếp theo, để kiểm tra xem 1 số có phải nguyên tố hay không, 
chúng tôi sẽ sử dụng thêm vòng lặp thứ 2 để kiểm tra việc chia hết.
"""

for munber in range(1,100):
    print(munber)
    for i in range(2,munber):
        if munber % i == 0:
            print(munber, "không phải là số nguyên tố")
            break
    else:
        print(munber, "là số nguyên tố")

# VD 2:
"""
Viết một chương trình chuyển đổi nhiệt độ từ độ C sang độ F hoặc ngược lại
"""
so_nhap_vao = float(input("Nhập số: "))
don_vi = input("Nhập đơn vị (C hoặc F): ")

if don_vi == "C":
    do_f = (so_nhap_vao*1.8) + 32
    print("Nhiệt độ sau khi chuyển đổi là: ", do_f, "F")
elif don_vi == "F":
    do_c = (so_nhap_vao - 32) / 1.8
    print("Nhiệt độ sau khi chuyển đổi là: ", do_c, "C")
else:    print("Đơn vị không hợp lệ. Vui lòng nhập C hoặc F.")
 # VD 3:
"""
Viết chương trình sắp xếp chuỗi do người dùng nhập vào phân tích bằng dấu phẩy
"""
chuoi = input("Nhập chuỗi: ")
chuoi_sap_xep = sorted(chuoi.split(","))
print("Chuỗi sau khi sắp xếp: ", ",".join(chuoi_sap_xep))

# VD 4:
"""
Tính bình phương của mỗi số trong danh sách
"""
danh_sach = [1, 2, 3, 4, 5]
binh_phuong = [i**2 for i in danh_sach]
print("Bình phương của các số trong danh sách: ", binh_phuong)

# VD 5:
"""
Tính trung bình cộng của một danh sách số
"""
day_so = [10, 20, 30, 40, 50]
tb = sum(day_so / len(day_so))
print("Trung bình cộng của danh sách là: ", tb)