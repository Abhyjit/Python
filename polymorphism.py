#Salary
class Employee:
    def __init__(self, name):
        self.name = name

    def calculate_salary(self):
        return 0

class PermanentEmployee(Employee):
    def __init__(self, name, basic_salary, bonus):
        super().__init__(name)
        self.basic_salary = basic_salary
        self.bonus = bonus

    def calculate_salary(self):
        return self.basic_salary + self.bonus
class ContractEmployee(Employee):
    def __init__(self, name, hours, hourly_rate):
        super().__init__(name)
        self.hours = hours
        self.hourly_rate = hourly_rate

    def calculate_salary(self):
        return self.hours * self.hourly_rate

class Intern(Employee):
    def __init__(self, name, stipend, days):
        super().__init__(name)
        self.stipend = stipend
        self.days = days

    def calculate_salary(self):
        return self.stipend * self.days
e1 = PermanentEmployee("abhy", 60000, 5000)
e2 = ContractEmployee("kathu", 160, 200)
e3 = Intern("pedhu", 500, 22)
employees = [e1, e2, e3]
for emp in employees:
    print(emp.name, "salary is", emp.calculate_salary())
