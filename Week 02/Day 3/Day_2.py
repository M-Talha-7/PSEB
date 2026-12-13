# List
fruits = ["apple", "banana", "orange"]
print("Original fruits:", fruits)
print("First fruit:", fruits[0])
fruits.append("grape")
fruits.insert(1, "mango")
fruits.remove("banana")
removed_fruit = fruits.pop()
print("Updated fruits:", fruits)
print("Removed fruit:", removed_fruit)
print("Number of fruits:", len(fruits))
print("Index of orange:", fruits.index("orange"))

# Tuple
coordinates = (4, 7, 4)
print(coordinates)
print(coordinates[0])
print("Count of 4:", coordinates.count(4))
print("Index of 7:", coordinates.index(7))
updated_coordinates = coordinates + (9,)
print("New tuple:", updated_coordinates)

# Dictionary
student = {"name": "Ahmed", "age": 16}
print("Student name:", student["name"])
student["age"] = 17
student["grade"] = "A"
print("Updated student:", student)
removed_grade = student.pop("grade")
print("Removed grade:", removed_grade)

# Set
numbers = {1, 2, 2, 3}
print("Set without duplicates:", sorted(numbers))
numbers.add(4)
numbers.discard(1)
print("Updated set:", sorted(numbers))
other_numbers = {3, 4, 5}
print("Union:", sorted(numbers | other_numbers))
print("Intersection:", sorted(numbers & other_numbers))

# For loop over a list
for fruit in fruits:
    print(fruit)

# Break: stop the loop after finding the target fruit.
for fruit in fruits:
    if fruit == "orange":
        print("Found orange.")
        break

# Continue: skip mango and process the remaining fruits.
for fruit in fruits:
    if fruit == "mango":
        continue
    print(fruit)

# For loop with range
for number in range(1, 4):
    print(number)

# While loop
count = 1
while count <= 3:
    print(count)
    count += 1

# Input function
name = input("Enter your name: ")
print("Hello,", name)

# Type casting
age_text = "15"
age = int(age_text)
print(age)
print(type(age))
