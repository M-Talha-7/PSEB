import math


# Object-Oriented Programming (OOP)
# A class is a blueprint that groups data (attributes) and actions (methods).
# An object is one instance made from a class.
# __init__ runs when an object is created and sets up its starting data.
# self refers to the current object.

# Classes and objects: Greet
class Greet:
    def __init__(self):
        print("Object created")

    def greet(self):
        print("Hello!")

    def goodbye(self):
        print("Goodbye!")


greet_object = Greet()
greet_object.greet()
greet_object.goodbye()

# Classes and objects: Animal
class Animal:
    class_name = "Animal"

    def __init__(self, name):
        self.name = name

    def introduce(self):
        print(f"This is a {self.name}.")


dog = Animal("dog")
cat = Animal("cat")
dog.introduce()
cat.introduce()
print(dog.class_name)

# Encapsulation: keep the balance inside the account and change it through methods.
class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.__balance = balance

    def credit(self, amount):
        if amount <= 0:
            return False
        self.__balance += amount
        return True

    def debit(self, amount):
        if amount <= 0 or amount > self.__balance:
            return False
        self.__balance -= amount
        return True

    def get_balance(self):
        return self.__balance


account = BankAccount("Ahmed", 1000)
account.credit(800)
account.debit(300)
print(f"{account.owner}'s balance: {account.get_balance()}")

# Inheritance: child classes reuse the data and methods of a parent class.
class NormalAccount(BankAccount):
    pass


# Polymorphism: StudentAccount uses the same debit() action with an extra fee.
class StudentAccount(BankAccount):
    fee = 10

    def debit(self, amount):
        if amount <= 0:
            return False
        return super().debit(amount + self.fee)


normal_account = NormalAccount("Sara", 1000)
student_account = StudentAccount("Ali", 1000)
normal_account.debit(100)
student_account.debit(100)
print(f"Normal account balance: {normal_account.get_balance()}")
print(f"Student account balance: {student_account.get_balance()}")

# Module: a module is a file of reusable Python code.
print("Square root of 25:", math.sqrt(25))