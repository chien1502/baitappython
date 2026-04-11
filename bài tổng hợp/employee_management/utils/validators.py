import re
from ..exceptions.employee_exceptions import InvalidSalaryError, InvalidAgeError

class Validator:
    @staticmethod
    def validate_age(age):
        if not (18 <= age <= 65):
            raise InvalidAgeError(age)
        return True

    @staticmethod
    def validate_salary(salary):
        if salary <= 0:
            raise InvalidSalaryError(salary)
        return True

    @staticmethod
    def validate_email(email):
        if "@" not in email:
            raise ValueError("Email sai định dạng (thiếu @)")
        return True

    @staticmethod
    def validate_score(score):
        if not (0 <= score <= 10):
            raise ValueError("Cập nhật điểm không trong 0-10")
        return True

    @staticmethod
    def validate_menu_choice(choice, min_val, max_val):
        try:
            val = int(choice)
            if not (min_val <= val <= max_val):
                raise ValueError
            return val
        except ValueError:
            raise ValueError(f"Nhập số khi menu yêu cầu ({min_val}-{max_val})")
