from .employee import Employee

class Manager(Employee):
    def __init__(self, id, name, base_salary, age=18, email="", performance_score=0, bonus=5000000):
        super().__init__(id, name, base_salary, age, email, performance_score)
        self.bonus = bonus

    def calculate_salary(self):
        return self.base_salary + self.bonus

    def __str__(self):
        return super().__str__() + f" | Loại: Manager | Phụ cấp: {self.bonus:,.0f}"
