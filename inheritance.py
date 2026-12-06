# Vehicle Management System

class Vehicle:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def display_vehicle(self):
        print("Brand :", self.brand)
        print("Model :", self.model)


class Car(Vehicle):
    def __init__(self, brand, model, fuel_type, seats):
        super().__init__(brand, model)
        self.fuel_type = fuel_type
        self.seats = seats

    def display_car(self):
        print("Car Details")
        self.display_vehicle()
        print("Fuel type :", self.fuel_type)
        print("No of seats :", self.seats)


class Bike(Vehicle):
    def __init__(self, brand, model, engine_cc, mileage):
        super().__init__(brand, model)
        self.engine_cc = engine_cc
        self.mileage = mileage

    def display_bike(self):
        print("Bike Details")
        self.display_vehicle()
        print("Engine capacity :", self.engine_cc, "cc")
        print("Mileage :", self.mileage, "km/l")


car1 = Car("Toyota", "Innova", "Diesel", 7)
car1.display_car()

print()

bike1 = Bike("Royal Enfield", "Classic 350", 349, 35)
bike1.display_bike()
