# Inheritance: a simple idea
# A car is a kind of vehicle, so it can use what every vehicle has in common.

# 1. Parent class: describe what all vehicles share.
class Vehicle:
    def __init__(self, brand):
        self.brand = brand

    def start(self):
        return f"{self.brand} vehicle is starting."


# 2. Child class: Car(Vehicle) means Car inherits from Vehicle.
# Car gets the brand and start() method, and can add its own behavior.
class Car(Vehicle):
    def drive(self):
        return f"The {self.brand} car is driving."


# 3. Create a car. The inherited start() and its own drive() both work.
car = Car("Toyota")
print(car.start())
print(car.drive())

# Try it yourself: create a Bicycle child class with its own method.
