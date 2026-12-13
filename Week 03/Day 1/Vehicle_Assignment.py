# Assignment 1: create a vehicle and call its action.
class Vehicle:
    def __init__(self, color, brand):
        self.color = color
        self.brand = brand

    def action(self):
        print("Drive")


car1 = Vehicle("Red", "Honda")
car1.action()

# Assignment 2: child classes can use or change the parent's action.
class Bike(Vehicle):
    def action(self):
        print("Ride")


class Car(Vehicle):
    pass


bike1 = Bike("Black", "Yamaha")
bike1.action()

car2 = Car("Blue", "Toyota")
car2.action()
