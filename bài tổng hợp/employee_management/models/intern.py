from .employee import Employee

class Intern(Employee):
    def __init__(self, id, name, base_salary, age=18, email="", performance_score=0, university=""):
        super().__init__(id, name, base_salary, age, email, performance_score)
        self.university = university

    def calculate_salary(self):
        # Intern salary is 50% of base salary
        return self.base_salary * 0.5

    def __str__(self):
        return super().__str__() + f" | Loại: Intern | Trường: {self.university}"
