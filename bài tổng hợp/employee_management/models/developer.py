from .employee import Employee

class Developer(Employee):
    def __init__(self, id, name, base_salary, age=18, email="", performance_score=0, language="Python"):
        super().__init__(id, name, base_salary, age, email, performance_score)
        self.language = language

    def calculate_salary(self):
        # Developer gets 10% bonus if performance > 8
        bonus = self.base_salary * 0.1 if self.performance_score > 8 else 0
        return self.base_salary + bonus

    def __str__(self):
        return super().__str__() + f" | Loại: Developer | Ngôn ngữ: {self.language}"
