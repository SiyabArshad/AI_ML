#Tuple (Immutable)
#Faster than list
#Used as dict keys
#Ordered
#Allows duplicates
#Indexed
#Complexity O(1) for access
#Complexity O(n) for search
# Creating a tuple
fruits_tuple = ("apple", "banana", "cherry")
print("Original tuple:", fruits_tuple)
# Accessing elements
print("First fruit in tuple:", fruits_tuple[0])
print("Last fruit in tuple:", fruits_tuple[-1])
# Tuple unpacking
a, b, c = fruits_tuple
print("Unpacked values:", a, b, c)
# Nested tuples
nested_tuple = (1, 2, (3, 4), 5)
print("Element at index 2, index 1:", nested_tuple[2][1])
# Tuple methods
count_banana = fruits_tuple.count("banana")
print("Count of 'banana' in tuple:", count_banana)
index_cherry = fruits_tuple.index("cherry")
print("Index of 'cherry' in tuple:", index_cherry)
# Looping through a tuple
for fruit in fruits_tuple:
    print("Fruit in tuple:", fruit)
# Checking membership
print("Is 'apple' in the tuple?", "apple" in fruits_tuple)
print("Is 'date' not in the tuple?", "date" not in fruits_tuple)
# Concatenating tuples
more_fruits = ("date", "elderberry")
combined_tuple = fruits_tuple + more_fruits
print("Combined tuple:", combined_tuple)
# Repeating tuples
repeated_tuple = fruits_tuple * 2
print("Repeated tuple:", repeated_tuple)
# Length of tuple
print("Length of fruits_tuple:", len(fruits_tuple))
# Converting list to tuple
fruits_list = ["fig", "grape", "honeydew"]
fruits_tuple_from_list = tuple(fruits_list)
print("Tuple from list:", fruits_tuple_from_list)
# Converting tuple to list
tuple_to_list = list(fruits_tuple)
print("List from tuple:", tuple_to_list)
#interview questions of tuple
print("Maximum fruit in tuple (lexicographically):", max(fruits_tuple))
print("Minimum fruit in tuple (lexicographically):", min(fruits_tuple)) 