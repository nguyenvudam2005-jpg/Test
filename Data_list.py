# Bài học kiểu dữ liệu list trong Python
"""
Time: 07/03/2026
Author: Nguyễn Vũ Đảm  
"""
# Kiểu dữ liệu list trong Python
# List là một kiểu dữ liệu có thể chứa nhiều giá trị khác nhau, được đặt trong dấu ngoặc vuông [] và các giá trị được phân tách bằng dấu phẩy.
# List có thể chứa các kiểu dữ liệu khác nhau như số, chuỗi, boolean, thậm chí là các list khác.
# List có thể thay đổi được (mutable), nghĩa là bạn có thể thêm, xóa hoặc thay đổi các phần tử trong list sau khi nó đã được tạo ra.
# Cách tạo list và truy cập phần tử trong list
# Cách thêm, xóa và thay đổi phần tử trong list     
# Cách sử dụng một số phương thức phổ biến của list như append(), remove(), pop(), sort(), reverse()...
# VD: Tạo một list và truy cập phần tử
my_list = [1, "Hello", True, 3.14]
print(my_list[0])  # In ra phần tử đầu tiên
print(my_list[1])  # In ra phần tử thứ hai
print(my_list[2])  # In ra phần tử thứ ba
print(my_list[3])  # In ra phần tử thứ tư
# VD: Thêm, xóa và thay đổi phần tử trong list
my_list.append("World")  # Thêm phần tử vào cuối list
print(my_list)  # In ra list sau khi thêm phần tử
my_list.remove(True)  # Xóa phần tử True khỏi list
print(my_list)  # In ra list sau khi xóa phần tử
my_list[1] = "Hi"  # Thay đổi phần tử thứ hai thành "Hi"
print(my_list)  # In ra list sau khi thay đổi phần tử
# VD: Sử dụng một số phương thức phổ biến của list
my_list.sort()  # Sắp xếp list (chỉ áp dụng cho các phần tử có thể so sánh được)
print(my_list)  # In ra list sau khi sắp xếp
my_list.reverse()  # Đảo ngược thứ tự của list
print(my_list)  # In ra list sau khi đảo ngược
# Đo độ dài của list
print(len(my_list))  # In ra độ dài của list
# Kiểm tra xem một phần tử có tồn tại trong list hay không
print(3.14 in my_list)  # Kiểm tra xem 3.14 có tồn tại trong list hay không
print("Hello" in my_list)  # Kiểm tra xem "Hello" có tồn tại trong list hay không
# Đếm số lượng phần tử trong list
print(my_list.count(1))  # Đếm số lượng phần tử 1 trong list
print(my_list.count("Hi"))  # Đếm số lượng phần tử "Hi" trong list
# Lấy một phần của list (slicing)
print(my_list[1:3])  # Lấy phần tử từ vị trí 1 đến vị trí 2 (không bao gồm vị trí 3)
print(my_list[:2])  # Lấy phần tử từ đầu đến vị trí 1
print(my_list[2:])  # Lấy phần tử từ vị trí 2 đến cuối list
# Kết hợp hai list
list1 = [1, 2, 3]
list2 = ["a", "b", "c"]
combined_list = list1 + list2  # Kết hợp hai list
print(combined_list)  # In ra list sau khi kết hợp
# Nhân đôi list
doubled_list = list1 * 2  # Nhân đôi list
print(doubled_list)  # In ra list sau khi nhân đôi
# Lặp qua các phần tử trong list
for item in my_list:
    print(item)  # In ra từng phần tử trong list
# Sử dụng list comprehension để tạo một list mới
squared_list = [x**2 for x in list1]  # Tạo một list mới chứa bình phương của các phần tử trong list1
print(squared_list)  # In ra list mới sau khi sử dụng list comprehension
# Sử dụng một số phương thức khác của list
my_list.insert(2, "Inserted")  # Chèn phần tử "Inserted" vào vị trí thứ 2
print(my_list)  # In ra list sau khi chèn phần tử
# Sử dụng pop() để lấy và xóa phần tử cuối cùng của list
last_element = my_list.pop()  # Lấy và xóa phần tử cuối cùng của list
print(last_element)  # In ra phần tử đã lấy
# In ra list sau khi sử dụng pop()
print(my_list)
# Sử dụng clear() để xóa tất cả phần tử trong list
my_list.clear()  # Xóa tất cả phần tử trong list
print(my_list)  # In ra list sau khi xóa tất cả phần tử
# Sử dụng copy() để tạo một bản sao của list
copied_list = my_list.copy()  # Tạo một bản sao của list
print(copied_list)  # In ra bản sao của list
# Sử dụng extend() để mở rộng list bằng cách thêm các phần tử từ một list khác
my_list.extend(list1)  # Mở rộng list bằng cách thêm các phần tử từ list1
print(my_list)  # In ra list sau khi mở rộng
# Sử dụng index() để tìm vị trí của phần tử trong list
index_of_2 = my_list.index(2)  # Tìm vị trí của phần
print(index_of_2)  # In ra vị trí của phần tử 2 trong list

