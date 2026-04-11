class Employee:
    def __init__(self, id, name, base_salary, age=18, email="", performance_score=0):
        self.id = id
        self.name = name
        self.base_salary = base_salary
        self.age = age
        self.email = email
        self.performance_score = performance_score
        self.projects = []

    def calculate_salary(self):
        return self.base_salary

    def __str__(self):
        return f"ID: {self.id} | Tên: {self.name} | Tuổi: {self.age} | Email: {self.email} | Lương CB: {self.base_salary:,.0f} | Điểm HS: {self.performance_score}"
