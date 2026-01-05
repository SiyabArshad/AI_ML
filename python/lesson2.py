#CONTROL FLOW STATEMENTS
# if, elif, else statements
age = 20
if age < 18:
    print("You are a minor.")
elif age >= 18 and age < 65:
    print("You are an adult.")
else:
    print("You are a senior citizen.")
print("After //= 2, num:", age)
# while loop
count = 0
while count < 5:
    print("Count is:", count)
    count += 1
# for loop
for i in range(5):
    print("Iteration:", i)
# break and continue statements
for i in range(10):
    if i == 5:
        break
    if i % 2 == 0:
        continue
    print("Current value of i:", i)
# nested loops
for i in range(3):
    for j in range(2):
        print("i:", i, "j:", j)
# pass statement
for i in range(5):
    if i < 3:
        pass
    else:
        print("i is:", i)
# FUNCTIONS
def greet(name):
    return "Hello, " + name + "!"
print(greet("Alice"))
def add(a, b):
    return a + b
print("Sum:", add(5, 10))
def factorial(n):
    if n == 0:
        return 1
    else:
        return n * factorial(n - 1)
print("Factorial of 5:", factorial(5))
# DEFAULT AND KEYWORD ARGUMENTS
def power(base, exponent=2):
    return base ** exponent
print("Power with default exponent:", power(3))
print("Power with specified exponent:", power(2, 3))
# VARIABLE SCOPE
x = 10
def modify_global():
    global x
    x += 5
modify_global()
print("Modified global x:", x)
def local_scope():
    y = 20
    print("Local y:", y)
local_scope()
# RETURNING MULTIPLE VALUES
def get_coordinates():
    return 10, 20
x_coord, y_coord = get_coordinates()
print("Coordinates:", x_coord, y_coord)
#*args and **kwargs
def func_with_args(*args, **kwargs):
    print("Positional arguments:", args)
    print("Keyword arguments:", kwargs)
func_with_args(1, 2, 3, name="Alice", age=30)
# LAMBDA FUNCTIONS
square = lambda x: x * x
print("Square of 4:", square(4))
add = lambda a, b: a + b
print("Sum using lambda:", add(3, 7))
# LIST COMPREHENSIONS
squares = [x * x for x in range(10)]
print("Squares from 0 to 9:", squares)
even_numbers = [x for x in range(20) if x % 2 == 0]
print("Even numbers from 0 to 19:", even_numbers)
# MAP, FILTER, REDUCE
from functools import reduce
numbers = [1, 2, 3, 4, 5]
squared_numbers = list(map(lambda x: x * x, numbers))
print("Squared numbers using map:", squared_numbers)
even_numbers = list(filter(lambda x: x % 2 == 0, numbers))
print("Even numbers using filter:", even_numbers)
product = reduce(lambda x, y: x * y, numbers)
print("Product of all numbers using reduce:", product)
# EXCEPTION HANDLING
try:
    result = 10 / 0
except ZeroDivisionError:
    print("Error: Division by zero is not allowed.")
try:
    num = int(input("Enter a number: "))
    print("You entered:", num)
except ValueError:
    print("Error: Invalid input. Please enter a valid integer.")
# IMPORTING MODULES
import math
#math important methods
print("Value of pi:", math.pi)
print("Square root of 16:", math.sqrt(16))
import random
print("Random number between 1 and 10:", random.randint(1, 10))
import datetime
now = datetime.datetime.now()
print("Current date and time:", now)
