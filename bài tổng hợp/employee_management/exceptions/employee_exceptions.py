class EmployeeException(Exception):
    """Base exception cho hệ thống nhân viên"""
    pass

class EmployeeNotFoundError(EmployeeException):
    """Lỗi không tìm thấy nhân viên"""
    def __init__(self, employee_id):
        self.employee_id = employee_id
        super().__init__(f"Không tìm thấy nhân viên có ID: {employee_id}")

class InvalidSalaryError(EmployeeException):
    """Lỗi lương không hợp lệ"""
    def __init__(self, salary):
        self.salary = salary
        super().__init__(f"Lương không hợp lệ: {salary} (phải > 0)")

class InvalidAgeError(EmployeeException):
    """Lỗi tuổi không hợp lệ"""
    def __init__(self, age):
        self.age = age
        super().__init__(f"Lỗi tuổi không hợp lệ: {age} (phải từ 18-65)")

class ProjectAllocationError(EmployeeException):
    """Lỗi phân công dự án"""
    def __init__(self, message="Nhân viên đã đạt giới hạn 5 dự án"):
        super().__init__(message)

class DuplicateEmployeeError(EmployeeException):
    """Lỗi trùng mã nhân viên"""
    def __init__(self, employee_id):
        self.employee_id = employee_id
        super().__init__(f"Lỗi trùng mã nhân viên: {employee_id}")
