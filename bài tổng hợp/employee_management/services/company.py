from ..exceptions.employee_exceptions import (
    EmployeeNotFoundError, 
    ProjectAllocationError, 
    DuplicateEmployeeError
)
from ..models import Manager, Developer, Intern

class Company:
    def __init__(self, name="TechCorp"):
        self.name = name
        self.employees = []

    def add_employee(self, employee):
        if self.find_by_id(employee.id, raise_if_not_found=False):
            raise DuplicateEmployeeError(employee.id)
        self.employees.append(employee)
        print(f"Đã thêm nhân viên: {employee.name}")

    def find_by_id(self, emp_id, raise_if_not_found=True):
        for emp in self.employees:
            if emp.id == emp_id:
                return emp
        if raise_if_not_found:
            raise EmployeeNotFoundError(emp_id)
        return None

    def remove_employee(self, emp_id):
        emp = self.find_by_id(emp_id)
        self.employees.remove(emp)
        print(f"Đã xóa nhân viên {emp.name} (nghỉ việc).")

    def assign_project(self, emp_id, project_name):
        emp = self.find_by_id(emp_id)
        if len(emp.projects) >= 5:
            raise ProjectAllocationError()
        emp.projects.append(project_name)
        print(f"Đã phân công dự án '{project_name}' cho {emp.name}.")

    def remove_project(self, emp_id, project_name):
        emp = self.find_by_id(emp_id)
        if project_name in emp.projects:
            emp.projects.remove(project_name)
            print(f"Đã xóa dự án '{project_name}' khỏi {emp.name}.")
        else:
            print(f"Nhân viên {emp.name} không tham gia dự án '{project_name}'.")

    def search_by_name(self, name):
        results = [emp for emp in self.employees if name.lower() in emp.name.lower()]
        return results

    def search_dev_by_language(self, language):
        results = [emp for emp in self.employees if isinstance(emp, Developer) and language.lower() in emp.language.lower()]
        return results

    def promote(self, emp_id):
        emp = self.find_by_id(emp_id)
        index = self.employees.index(emp)
        
        if isinstance(emp, Intern):
            new_emp = Developer(emp.id, emp.name, emp.base_salary * 1.5, emp.age, emp.email, emp.performance_score)
            self.employees[index] = new_emp
            print(f"Đã thăng chức {emp.name} từ Intern lên Developer.")
        elif isinstance(emp, Developer):
            new_emp = Manager(emp.id, emp.name, emp.base_salary * 1.2, emp.age, emp.email, emp.performance_score)
            self.employees[index] = new_emp
            print(f"Đã thăng chức {emp.name} từ Developer lên Manager.")
        else:
            print("Nhân viên này đã là Manager hoặc không thể thăng chức tiếp.")

    def get_top_10_most_projects(self):
        return sorted(self.employees, key=lambda x: len(x.projects), reverse=True)[:10]

    def get_top_10_least_projects(self):
        return sorted(self.employees, key=lambda x: len(x.projects))[:10]

    def get_employees_with_one_project(self):
        return [emp for emp in self.employees if len(emp.projects) == 1]

    def downsize_personnel(self, emp_ids):
        removed_count = 0
        for emp_id in emp_ids:
            try:
                emp = self.find_by_id(emp_id)
                self.employees.remove(emp)
                print(f"Đã cắt giảm nhân viên: {emp.name} (ID: {emp_id})")
                removed_count += 1
            except EmployeeNotFoundError:
                print(f"Không tìm thấy nhân viên ID {emp_id} để cắt giảm.")
        return removed_count
