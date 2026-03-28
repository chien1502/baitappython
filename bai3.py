
import time

try:
    birth_year = int(input("Nhập năm sinh: "))
    
    current_time = time.localtime()
    current_year = current_time.tm_year
    
    age = current_year - birth_year
    
    if age >= 0:
        print(f"Năm sinh {birth_year}, vậy bạn {age} tuổi.")
    else:
        print("Năm sinh không hợp lệ (lớn hơn năm hiện tại)")
except ValueError:
    print("Vui lòng nhập năm sinh là số nguyên hợp lệ")
