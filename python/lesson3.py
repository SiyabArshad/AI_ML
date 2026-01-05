#LIST IN PYTHON
#Ordered
#Allows duplicates
#Mutable
#Indexed
#Complexity O(1) for access and modification
#Complexity O(n) for search and deletion
# Creating a list
fruits = ["apple", "banana", "cherry"]
print("Original list:", fruits)
# Accessing elements
print("First fruit:", fruits[0])
print("Last fruit:", fruits[-1])
# Modifying elements
fruits[1] = "blueberry"
print("Modified list:", fruits)
# Adding elements
fruits.append("date")
print("List after appending:", fruits)
fruits.insert(1, "avocado")
print("List after inserting:", fruits)
# Removing elements
fruits.remove("cherry")
print("List after removing cherry:", fruits)
popped_fruit = fruits.pop()
print("Popped fruit:", popped_fruit)
print("List after popping:", fruits)
# List slicing
print("Sliced list (first two fruits):", fruits[0:2])
# List comprehension
squared_numbers = [x * x for x in range(10)]
print("Squared numbers from 0 to 9:", squared_numbers)
# Nested lists
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
print("Element at row 2, column 3:", matrix[1][2])
# List methods
numbers = [5, 2, 9, 1, 5, 6]
numbers.sort()
print("Sorted numbers:", numbers)
numbers.reverse()
print("Reversed numbers:", numbers)
print("Index of 5:", numbers.index(5))
print("Count of 5:", numbers.count(5))
# Looping through a list
for fruit in fruits:
    print("Fruit:", fruit)
# Checking membership
print("Is 'banana' in the list?", "banana" in fruits)
print("Is 'date' not in the list?", "date" not in fruits)
# Copying a list
fruits_copy = fruits.copy()
print("Copied list:", fruits_copy)
# Clearing a list
fruits.clear()
print("Cleared list:", fruits)
#interview quetsion of list
print("Length of numbers list:", len(numbers))
print("Maximum number in numbers list:", max(numbers))
print("Minimum number in numbers list:", min(numbers))
print("Sum of numbers in numbers list:", sum(numbers))
