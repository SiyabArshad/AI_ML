#Dictionary
# Key-Value pairs
# Unordered, Mutable, Indexed
# Complexity O(1) for access, insertion, and deletion on average
# Complexity O(n) for search
# Creating a dictionary
person = {"name": "Alice", "age": 30, "city": "New York"}
print("Original dictionary:", person)
# Accessing values
print("Name:", person["name"])
print("Age:", person.get("age"))
# Modifying values
person["age"] = 31
print("Modified dictionary:", person)
# Adding key-value pairs
person["job"] = "Engineer"
print("Dictionary after adding job:", person)
# Removing key-value pairs
del person["city"]
print("Dictionary after deleting city:", person)
popped_value = person.pop("job")
print("Popped value (job):", popped_value)
print("Dictionary after popping job:", person)
# Looping through a dictionary
for key in person:
    print("Key:", key, "Value:", person[key])
for key, value in person.items():
    print("Key:", key, "Value:", value)
# Checking membership
print("Is 'name' in the dictionary?", "name" in person)
print("Is 'city' not in the dictionary?", "city" not in person)
# Dictionary comprehension
squared_dict = {x: x * x for x in range(5)}
print("Squared dictionary from 0 to 4:", squared_dict)
# Length of dictionary
print("Length of person dictionary:", len(person))
# Converting list of tuples to dictionary
list_of_tuples = [("a", 1), ("b", 2), ("c", 3)]
dict_from_tuples = dict(list_of_tuples)
print("Dictionary from list of tuples:", dict_from_tuples)
# Converting dictionary to list of tuples
dict_to_tuples = list(person.items())
print("List of tuples from dictionary:", dict_to_tuples)
#interview questions of dictionary
print("Maximum key in person dictionary (lexicographically):", max(person.keys()))
print("Minimum key in person dictionary (lexicographically):", min(person.keys()))
print("Sum of ages in person dictionary:", person.get("age", 0))
print("Keys in person dictionary:", list(person.keys()))
print("Values in person dictionary:", list(person.values()))
# Merging two dictionaries
person2 = {"hobby": "painting", "age": 32}
person.update(person2)
print("Merged dictionary:", person)
# Clearing a dictionary
person.clear()
print("Cleared dictionary:", person)
# Copying a dictionary
person_copy = person2.copy()
print("Copied dictionary:", person_copy)
# Dictionary methods
print("Get age from person2:", person2.get("age"))
print("Items in person2:", person2.items())
print("Keys in person2:", person2.keys())
print("Values in person2:", person2.values())
# Setting default value
default_city = person2.setdefault("city", "Unknown")
print("Person2 after setting default city:", person2)
# Popitem method
popped_item = person2.popitem()
print("Popped item from person2:", popped_item)
print("Person2 after popping an item:", person2)
# Updating dictionary with another dictionary
additional_info = {"country": "USA", "age": 33}
person2.update(additional_info)
print("Person2 after updating with additional info:", person2)
# Using fromkeys method
keys = ["x", "y", "z"]
default_dict = dict.fromkeys(keys, 0)
print("Dictionary from keys with default value:", default_dict)
# Clearing the default_dict
default_dict.clear()
print("Cleared default_dict:", default_dict)
# Checking if dictionary is empty
is_empty = len(default_dict) == 0
print("Is default_dict empty?", is_empty)
# Dictionary comprehension with condition
even_squares = {x: x * x for x in range(10) if x % 2 == 0}
print("Even squares dictionary from 0 to 9:", even_squares) 
# Nested dictionaries
nested_dict = {"person1": {"name": "Bob", "age": 25}, "person2": {"name": "Carol", "age": 28}}
print("Nested dictionary:", nested_dict)
print("Name of person1:", nested_dict["person1"]["name"])
print("Age of person2:", nested_dict["person2"]["age"])
# Updating nested dictionary
nested_dict["person1"]["age"] = 26
print("Nested dictionary after updating person1's age:", nested_dict)
# Looping through nested dictionary
for person_key, details in nested_dict.items():
    print("Details of", person_key)
    for key, value in details.items():
        print("  ", key + ":", value)
# Merging nested dictionaries
additional_nested = {"person3": {"name": "Dave", "age": 22}}
nested_dict.update(additional_nested)
print("Nested dictionary after merging:", nested_dict)
# Copying nested dictionary
nested_dict_copy = nested_dict.copy()
print("Copied nested dictionary:", nested_dict_copy)
# Clearing nested dictionary
nested_dict.clear()
print("Cleared nested dictionary:", nested_dict)
# Checking membership in nested dictionary
print("Is 'person1' in nested_dict_copy?", "person1" in nested_dict_copy)
print("Is 'person4' not in nested_dict_copy?", "person4" not in nested_dict_copy)  
# Length of nested dictionary
print("Length of nested_dict_copy:", len(nested_dict_copy))
# Dictionary comprehension with nested dictionaries
nested_comprehension = {f"person{i}": {"id": i, "square": i * i} for i in range(3)}
print("Nested dictionary comprehension:", nested_comprehension) 
# Interview question: Find the person with maximum age in nested_dict_copy
max_age_person = max(nested_dict_copy.items(), key=lambda item: item[1]["age"])
print("Person with maximum age:", max_age_person)   
# Interview question: Find the person with minimum age in nested_dict_copy
min_age_person = min(nested_dict_copy.items(), key=lambda item: item[1]["age"])
print("Person with minimum age:", min_age_person)

