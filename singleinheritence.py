#1

class Employee:
    def __init__(self, emp_id, emp_name):
        self.emp_id = emp_id
        self.emp_name = emp_name


class Salary(Employee):
    def __init__(self, emp_id, emp_name, basic_salary, bonus):
        super().__init__(emp_id, emp_name)
        self.basic_salary = basic_salary
        self.bonus = bonus

    def total_salary(self):
        return self.basic_salary + self.bonus

    def display(self):
        print("Employee ID :", self.emp_id)
        print("Employee Name :", self.emp_name)
        print("Basic salary :", self.basic_salary)
        print("Bonus :", self.bonus)
        print("Total Salary :", self.total_salary())


e1 = Salary(101, "abhy", 60000, 2000)
e1.display()

print()

#2

class Vehicle:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model


class Car(Vehicle):
    def __init__(self, brand, model, fuel_type, seating_capacity):
        super().__init__(brand, model)
        self.fuel_type = fuel_type
        self.seating_capacity = seating_capacity

    def display_info(self):
        print("Brand :", self.brand)
        print("Model :", self.model)
        print("fuel type :", self.fuel_type)
        print("Seating capacity :", self.seating_capacity)


c1 = Car("Honda", "Cb", "Petrol", 5)
c1.display_info()
