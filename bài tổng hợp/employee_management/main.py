import sys
import os

# Thêm thư mục hiện tại vào sys.path để có thể import các package nội bộ
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from employee_management.models import Manager, Developer, Intern
from employee_management.services import Company, Payroll
from employee_management.utils import Validator, Formatter
from employee_management.exceptions.employee_exceptions import (
    EmployeeException, 
    EmployeeNotFoundError, 
    InvalidSalaryError, 
    InvalidAgeError, 
    ProjectAllocationError, 
    DuplicateEmployeeError
)

def main():
    company = Company("Tech Management System")
    payroll = Payroll()
    
    # Dữ liệu mẫu ban đầu
    try:
        company.add_employee(Manager("M01", "Nguyễn Văn A", 20000000, 30, "a@tech.com", 9))
        company.add_employee(Developer("D01", "Trần Thị B", 15000000, 25, "b@tech.com", 8.5, "Java"))
        company.add_employee(Intern("I01", "Lê Văn C", 6000000, 20, "c@tech.com", 4, "ĐH Bách Khoa"))
    except Exception as e:
        print(f"Lỗi khởi tạo dữ liệu: {e}")

    while True:
        print(Formatter.format_title("Hệ Thống Quản Lý Nhân Viên"))
        print("1. Thêm nhân viên mới")
        print("2. Hiển thị danh sách nhân viên")
        print("3. Tìm kiếm nhân viên")
        print("4. Quản lý lương")
        print("5. Quản lý dự án")
        print("6. Đánh giá hiệu suất")
        print("7. Quản lý nhân sự")
        print("8. Thống kê báo cáo")
        print("9. Thoát")
        print("="*30)
        
        try:
            choice_raw = input("Chọn chức năng (1-9): ")
            choice = Validator.validate_menu_choice(choice_raw, 1, 9)
            
            if choice == 1:
                print("\na. Thêm Manager | b. Thêm Developer | c. Thêm Intern")
                sub_choice = input("Chọn loại: ").lower()
                emp_id = input("Nhập ID: ")
                name = input("Nhập tên: ")
                age = int(input("Nhập tuổi: "))
                Validator.validate_age(age)
                email = input("Nhập email: ")
                Validator.validate_email(email)
                salary = float(input("Nhập lương cơ bản: "))
                Validator.validate_salary(salary)
                
                if sub_choice == 'a':
                    bonus = float(input("Nhập phụ cấp: ") or 5000000)
                    company.add_employee(Manager(emp_id, name, salary, age, email, 0, bonus))
                elif sub_choice == 'b':
                    lang = input("Nhập ngôn ngữ lập trình: ") or "Python"
                    company.add_employee(Developer(emp_id, name, salary, age, email, 0, lang))
                elif sub_choice == 'c':
                    uni = input("Nhập trường đại học: ")
                    company.add_employee(Intern(emp_id, name, salary, age, email, 0, uni))
                else:
                    print("Lựa chọn loại nhân viên không hợp lệ.")

            elif choice == 2:
                if not company.employees: raise IndexError("Chưa có dữ liệu")
                print("\na. Tất cả | b. Theo loại | c. Theo hiệu suất")
                sub = input("Chọn: ").lower()
                if sub == 'a':
                    for e in company.employees: print(e)
                elif sub == 'b':
                    t = input("Nhập loại (Manager/Developer/Intern): ")
                    found = [e for e in company.employees if t.lower() in str(type(e)).lower()]
                    for e in found: print(e)
                elif sub == 'c':
                    sorted_emps = sorted(company.employees, key=lambda x: x.performance_score, reverse=True)
                    for e in sorted_emps: print(e)

            elif choice == 3:
                print("\na. Theo ID | b. Theo tên | c. Theo ngôn ngữ")
                sub = input("Chọn: ").lower()
                if sub == 'a':
                    eid = input("Nhập ID: ")
                    print(company.find_by_id(eid))
                elif sub == 'b':
                    name = input("Nhập tên: ")
                    for e in company.search_by_name(name): print(e)
                elif sub == 'c':
                    lang = input("Nhập ngôn ngữ: ")
                    for e in company.search_dev_by_language(lang): print(e)

            elif choice == 4:
                print("\na. Lương từng người | b. Tổng lương | c. Top 3")
                sub = input("Chọn: ").lower()
                if sub == 'a':
                    for e in company.employees:
                        print(f"{e.name}: {Formatter.format_currency(e.calculate_salary())}")
                elif sub == 'b':
                    total = payroll.calculate_total_salary(company.employees)
                    print(f"Tổng lương: {Formatter.format_currency(total)}")
                elif sub == 'c':
                    top3 = payroll.get_top_3_salary(company.employees)
                    for i, e in enumerate(top3, 1):
                        print(f"{i}. {e.name}: {Formatter.format_currency(e.calculate_salary())}")

            elif choice == 5:
                print("\na. Phân công | b. Xóa dự án | c. Xem dự án")
                print("d. Top 10 tham gia nhiều dự án nhất")
                print("e. Top 10 tham gia ít dự án nhất")
                print("f. Danh sách tham gia 1 dự án và chức vụ")
                sub = input("Chọn: ").lower()
                
                if sub in ['a', 'b', 'c']:
                    eid = input("Nhập ID: ")
                    if sub == 'a':
                        p = input("Tên dự án: ")
                        company.assign_project(eid, p)
                    elif sub == 'b':
                        p = input("Tên dự án cần xóa: ")
                        company.remove_project(eid, p)
                    elif sub == 'c':
                        emp = company.find_by_id(eid)
                        print(f"Dự án của {emp.name}: {', '.join(emp.projects) or 'Trống'}")
                elif sub == 'd':
                    top_most = company.get_top_10_most_projects()
                    for i, e in enumerate(top_most, 1):
                        print(f"{i}. {e.name} ({type(e).__name__}): {len(e.projects)} dự án")
                elif sub == 'e':
                    top_least = company.get_top_10_least_projects()
                    for i, e in enumerate(top_least, 1):
                        print(f"{i}. {e.name} ({type(e).__name__}): {len(e.projects)} dự án")
                elif sub == 'f':
                    one_project = company.get_employees_with_one_project()
                    for e in one_project:
                        print(f"{e.name} - Chức vụ: {type(e).__name__} - Dự án: {e.projects[0]}")

            elif choice == 6:
                print("\na. Cập nhật điểm | b. Nhân viên xuất sắc | c. Cần cải thiện")
                sub = input("Chọn: ").lower()
                if sub == 'a':
                    eid = input("Nhập ID: ")
                    score = float(input("Nhập điểm (0-10): "))
                    Validator.validate_score(score)
                    emp = company.find_by_id(eid)
                    emp.performance_score = score
                    print(f"Đã cập nhật cho {emp.name}")
                elif sub == 'b':
                    for e in [x for x in company.employees if x.performance_score > 8]: print(e)
                elif sub == 'c':
                    for e in [x for x in company.employees if x.performance_score < 5]: print(e)

            elif choice == 7:
                print("\na. Xóa nhân viên | b. Tăng lương | c. Thăng chức | d. Cắt giảm nhân sự (nhiều người)")
                sub = input("Chọn: ").lower()
                if sub == 'd':
                    ids_input = input("Nhập danh sách ID cần cắt giảm (cách nhau bởi dấu phẩy): ")
                    emp_ids = [eid.strip() for eid in ids_input.split(',')]
                    count = company.downsize_personnel(emp_ids)
                    print(f"Tổng số nhân viên đã cắt giảm: {count}")
                else:
                    eid = input("Nhập ID: ")
                    if sub == 'a':
                        company.remove_employee(eid)
                    elif sub == 'b':
                        amt = float(input("Số tiền tăng: "))
                        emp = company.find_by_id(eid)
                        emp.base_salary += amt
                        print(f"Lương mới của {emp.name}: {Formatter.format_currency(emp.base_salary)}")
                    elif sub == 'c':
                        company.promote(eid)

            elif choice == 8:
                print("\na. Số lượng theo loại | b. Tổng lương | c. Dự án TB")
                sub = input("Chọn: ").lower()
                if sub == 'a':
                    stats = payroll.get_stats_by_type(company.employees)
                    for k, v in stats.items(): print(f"{k}: {v}")
                elif sub == 'b':
                    total = payroll.calculate_total_salary(company.employees)
                    print(f"Tổng lương toàn công ty: {Formatter.format_currency(total)}")
                elif sub == 'c':
                    if not company.employees: raise IndexError("Chưa có dữ liệu")
                    avg = sum(len(e.projects) for e in company.employees) / len(company.employees)
                    print(f"Dự án trung bình: {avg:.2f}")

            elif choice == 9:
                print("Đang thoát...")
                break

        except EmployeeNotFoundError as e:
            print(f"Lỗi: {e}. Vui lòng quay lại menu.")
        except (InvalidSalaryError, InvalidAgeError, ProjectAllocationError, DuplicateEmployeeError) as e:
            print(f"Lỗi nghiệp vụ: {e}. Yêu cầu nhập lại hoặc kiểm tra.")
        except ValueError as e:
            print(f"Lỗi dữ liệu: {e}")
        except IndexError as e:
            print(f"Thông báo: {e}")
        except Exception as e:
            print(f"Lỗi hệ thống không xác định: {e}")

if __name__ == "__main__":
    main()
