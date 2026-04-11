from ..models import Manager, Developer, Intern

class Payroll:
    @staticmethod
    def calculate_total_salary(employees):
        if not employees:
            raise IndexError("Chưa có dữ liệu")
        return sum(emp.calculate_salary() for emp in employees)

    @staticmethod
    def get_top_3_salary(employees):
        if not employees:
            raise IndexError("Chưa có dữ liệu")
        sorted_emps = sorted(employees, key=lambda x: x.calculate_salary(), reverse=True)
        return sorted_emps[:3]

    @staticmethod
    def get_stats_by_type(employees):
        if not employees:
            raise IndexError("Chưa có dữ liệu")
        stats = {"Manager": 0, "Developer": 0, "Intern": 0}
        for emp in employees:
            if isinstance(emp, Manager): stats["Manager"] += 1
            elif isinstance(emp, Developer): stats["Developer"] += 1
            elif isinstance(emp, Intern): stats["Intern"] += 1
        return stats
