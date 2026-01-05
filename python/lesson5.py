#Set (Unique)
#Properties: Unordered, Mutable, No Duplicates  
#Complexity O(1) for access, addition, and deletion on average
#Complexity O(n) for search
# Creating a set
fruits_set = {"apple", "banana", "cherry"}
print("Original set:", fruits_set)
# Adding elements
fruits_set.add("date")
print("Set after adding date:", fruits_set)
# Removing elements
fruits_set.remove("banana")
print("Set after removing banana:", fruits_set)
fruits_set.discard("kiwi")  # No error if element not found
print("Set after discarding kiwi (not present):", fruits_set)
# Set operations
set_a = {1, 2, 3, 4}
set_b = {3, 4, 5, 6}
print("Union of set_a and set_b:", set_a | set_b)
print("Intersection of set_a and set_b:", set_a & set_b)
print("Difference of set_a and set_b:", set_a - set_b)
print("Symmetric difference of set_a and set_b:", set_a ^ set_b)
# Looping through a set
for fruit in fruits_set:
    print("Fruit in set:", fruit)
# Checking membership
print("Is 'apple' in the set?", "apple" in fruits_set)
print("Is 'banana' not in the set?", "banana" not in fruits_set)
# Set comprehension
squared_set = {x * x for x in range(5)}
print("Squared set from 0 to 4:", squared_set)
# Length of set
print("Length of fruits_set:", len(fruits_set))
# Converting list to set
fruits_list = ["apple", "banana", "apple", "cherry"]
fruits_set_from_list = set(fruits_list)
print("Set from list (duplicates removed):", fruits_set_from_list)
# Converting set to list
set_to_list = list(fruits_set)
print("List from set:", set_to_list)
#interview questions of set
print("Maximum in set_a:", max(set_a))
print("Minimum in set_a:", min(set_a))
print("Sum of elements in set_a:", sum(set_a))
