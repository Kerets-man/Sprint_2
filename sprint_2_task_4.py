class EmployeeSalary:
    hourly_payment = 400

    def __init__(self, name,hours,rest_days,email):
        self.name = name
        self.hours = hours
        self.rest_days = rest_days
        self.email = email

    @classmethod
    def get_hours(cls, hours=None, rest_days=0):
        if hours is not None:
            return hours
        return (7 - rest_days) * 8

    @classmethod
    def get_email(cls, email=None,name=None):
        if email is not None:
            return email
        else:
            return f"{name}@email.com"

    @classmethod
    def set_hourly_payment(cls, value):
        cls.hourly_payment = value

    def salary(self):
        hours = EmployeeSalary.get_hours(
            hours=self.hours,
            rest_days=self.rest_days
        )
        return hours * self.hourly_payment

emp = EmployeeSalary("Alex", None, 2, None)

print(EmployeeSalary.get_email(name=emp.name))
# Alex@email.com

print(emp.salary())