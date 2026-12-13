# Built-in functions
numbers = [4, 8, 2]
print("Length:", len(numbers))
print("Largest:", max(numbers))
print("Smallest:", min(numbers))
print("Total:", sum(numbers))
print("Rounded value:", round(3.14159, 2))
print("Data type:", type(numbers))


# custom functions
def greet(name):
    return "Hello, " + name + "!"


print(greet("Ahmed"))


def describe_number(number):
    if number > 0:
        return "The number is positive."
    else:
        return "The number is zero or negative."

# Return keyword
# A function can return a value for the rest of the program to use.
# Like measuring a room: return the area, then use it to estimate carpet cost.
# Unlike print(), return does not display the result by itself.
def calculate_area(length, width):
    return length * width


room_area = calculate_area(4, 3)
carpet_cost = room_area * 20
print("Room area:", room_area)
print("Estimated carpet cost:", carpet_cost)


# Conditional if else
age = 16
if age >= 18:
    print("You are an adult.")
else:
    print("You are not an adult.")

# Try except
try:
    converted_number = int("not a number")
    print(converted_number)
except:
    print("That text cannot be converted to a whole number.")

# if else, and try except together
try:
    user_number = int(input("Enter a whole number: "))
    print(describe_number(user_number))
except:
    print("Please enter a valid whole number.")