# DEMONSTRATING THE USE OF VARIABLES, CONSTANTS, AND PRINT FUNCTION

# Constants
PI = 3.14159
GRAVITY = 9.8
COMPANY_NAME = "TechCorp Inc."

# Variables (can change during program execution)
radius = 5.0
name = "Honest"
age = 30
is_student = True
scores = [90, 97, 83, 100]

# Calculations using variables and constants
circumference = 2 * PI * radius
area = PI * radius ** 2
weight_on_earth = 90 * GRAVITY  # Assuming mass of 90kg

# Using the print function to display output
print("=== BASIC PRINT STATEMENTS ===")
print("Hello, World!")
print(name)
print(age)

print("\n=== PRINTING MULTIPLE VALUES ===")
print("Name:", name, "Age:", age, "Is Student:", is_student)

print("\n=== USING F-STRINGS (FORMATTED STRINGS) ===")
print(f"Circumference of circle with radius {radius} is: {circumference:.2f}")
print(f"Area of the circle: {area:.2f}")
print(f"90kg mass weighs {weight_on_earth:.1f} Newtons on Earth")

print("\n=== PRINTING CONSTANTS ===")
print(f"Value of PI: {PI}")
print(f"Gravity constant: {GRAVITY}")
print(f"Company: {COMPANY_NAME}")

print("\n=== PRINTING LISTS ===")
print("Test scores:", scores)
print(f"Average score: {sum(scores)/len(scores):.1f}")

print("\n=== CHANGING VARIABLE VALUES ===")
print(f"Original age: {age}")
age = 32  # Changing the variable value
print(f"New age: {age}")

# Demonstrating different data types
print("\n=== DATA TYPES ===")
print(f"Name type: {type(name)}")        # str
print(f"Age type: {type(age)}")          # int
print(f"PI type: {type(PI)}")            # float
print(f"Is Student type: {type(is_student)}")  # bool
print(f"Scores type: {type(scores)}")    # list

print("\n=== PROGRAM COMPLETED ===")