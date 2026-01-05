x=10
y="Hello, World!"
z=True
print(x)
print(y)
print(z)
print(type(x))
print(type(y))
print(type(z))
print(isinstance(x, int))
print(isinstance(y, str))
print(isinstance(z, bool))
# BASIC DATA TYPES IN PYTHON
# Integer, String, Boolean,Float, None ,List, Tuple, Dictionary, Set
# PYTHON CODE EXECUTION
# CODE CONVERTED TO BYTECODE
# BYTECODE INTERPRETED BY PVM
# INTERPRETED LANGUAGE
# DYNAMIC TYPING
# VARIABLE NAMING CONVENTIONS
# snake_case
# camelCase
# PascalCase
# CONSTANT_CASE
# KEYWORDS AND IDENTIFIERS
# COMMENTS IN PYTHON
# SINGLE LINE COMMENT
# MULTI LINE COMMENT
""" This is a multi-line comment
in Python """
# PRINT FUNCTION
print("This is a print statement")
print('This is another print statement')
print("Value of x is:", x)
print("Value of y is:", y)
print("Value of z is:", z)
# TYPE CONVERSION
a = 5
b = 2.5
c = "10"
print(float(a))  # int to float
print(int(b))    # float to int
print(int(c))    # str to int
print(str(a))    # int to str
print(str(b))    # float to str
print(float(c))  # str to float 
# INPUT FUNCTION
name = input("Enter your name: ")
age = input("Enter your age: ")
print("Hello, " + name + "! You are " + age + " years old.")    
# BASIC ARITHMETIC OPERATIONS
num1 = 15
num2 = 4
print("Addition:", num1 + num2)
print("Subtraction:", num1 - num2)
print("Multiplication:", num1 * num2)
print("Division:", num1 / num2)
print("Floor Division:", num1 // num2)
print("Modulus:", num1 % num2)
print("Exponentiation:", num1 ** num2)  
# ORDER OF OPERATIONS
result = (num1 + num2) * (num1 - num2) / num2
print("Result of the expression:", result)      
# VARIABLES AND ASSIGNMENT
a = 10
b = 20
c = a + b
print("Value of c:", c)
# MULTIPLE ASSIGNMENT
x, y, z = 1, 2, 3
print("x:", x)
print("y:", y)
print("z:", z)
# SWAPPING VARIABLES
x, y = y, x
print("After swapping:")
print("x:", x)
print("y:", y)      
# AUGMENTED ASSIGNMENT OPERATORS
num = 10
num += 5
print("After += 5, num:", num)
num -= 3
print("After -= 3, num:", num)
num *= 2
print("After *= 2, num:", num)
num /= 4
print("After /= 4, num:", num)
num %= 3
print("After %= 3, num:", num)
num **= 2
print("After **= 2, num:", num)
num //= 2
print("After //= 2, num:", num)
# BASIC INPUT AND OUTPUT
user_input = input("Enter something: ")
print("You entered:", user_input)
# FORMATTED STRINGS (F-STRINGS)
name = "Alice"
age = 30
print(f"My name is {name} and I am {age} years old.")
# ESCAPE CHARACTERS
print("This is a line break:\nSee?")
print("This is a tab:\tSee?")
print("This is a backslash: \\")
print("He said, \"Hello!\"")
print('It\'s a beautiful day!')
# RAW STRINGS
raw_string = r"C:\Users\Name\Documents"
print(raw_string)
# MULTI-LINE STRINGS
multi_line_string = """This is a multi-line string.
It can span multiple lines.
Useful for long text blocks."""
print(multi_line_string)
# STRING METHODS
sample_string = "  Hello, Python!  "
print(sample_string.lower())
print(sample_string.upper())
print(sample_string.strip())
print(sample_string.replace("Python", "World"))
print(sample_string.split(","))
print(sample_string.find("Python"))
print(sample_string.startswith("  Hello"))
print(sample_string.endswith("!  "))
print(len(sample_string))
print(sample_string.count("o"))
print(sample_string.index("Python"))
print(sample_string.capitalize())
print(sample_string.title())
print(sample_string.center(30))
print(sample_string.isalpha())
print(sample_string.isdigit())
print(sample_string.isalnum())
print(sample_string.swapcase())
print(sample_string.rjust(30))
print(sample_string.ljust(30))
print(sample_string.zfill(30))
# STRING SLICING
text = "Hello, World!"
print(text[0])        # H
print(text[7])        # W
print(text[-1])       # !
print(text[0:5])     # Hello
print(text[7:12])    # World
print(text[:5])      # Hello
print(text[7:])      # World!
print(text[-6:])     # World!
print(text[::2])     # Hlo ol!
print(text[::-1])    # !dlroW ,olleH
# STRING CONCATENATION
str1 = "Hello"
str2 = "World"
greeting = str1 + ", " + str2 + "!"
print(greeting)
# STRING REPLICATION
repeat_str = "Ha! " * 3
print(repeat_str)
# STRING MEMBERSHIP
print("Hello" in text)   # True
print("Python" not in text)  # True
# STRING FORMATTING WITH %
name = "Bob"
age = 25
print("My name is %s and I am %d years old." % (name, age))
# STRING FORMATTING WITH format()
print("My name is {} and I am {} years old.".format(name, age))
print("My name is {0} and I am {1} years old.".format(name, age))
print("My name is {name} and I am {age} years old.".format(name=name, age=age))
# STRING IMMUTABILITY
original_str = "Hello"
modified_str = original_str.replace("H", "J")
print("Original String:", original_str)
print("Modified String:", modified_str)
# STRING ESCAPE SEQUENCES
print("First Line\nSecond Line")
print("Column1\tColumn2\tColumn3")
print("This is a backslash: \\")
print("He said, \"Hello!\"")
print('It\'s a beautiful day!')
# STRING RAW LITERALS
raw_str = r"C:\Users\Name\Documents"
print(raw_str)
# STRING MULTI-LINE LITERALS
multi_line_str = """This is a multi-line string.
It can span multiple lines.
Useful for long text blocks."""
print(multi_line_str)   
# STRING COMPARISON
str_a = "apple"
str_b = "banana"
print(str_a == str_b)      # False
print(str_a != str_b)      # True
print(str_a < str_b)       # True
print(str_a > str_b)       # False
print(str_a <= str_b)      # True
print(str_a >= str_b)      # False  
# STRING JOINING
words = ["Hello", "world", "from", "Python"]
joined_str = " ".join(words)
print(joined_str)
# STRING SPLITTING
sentence = "This is a sample sentence."
words_list = sentence.split(" ")
print(words_list)
# STRING STRIPPING
padded_str = "   Hello, World!   "
print(padded_str.strip())
print(padded_str.lstrip())
print(padded_str.rstrip())
# STRING FINDING AND REPLACING
text = "Hello, World! Welcome to the World of Python."
first_index = text.find("World")
print("First occurrence of 'World':", first_index)
replaced_text = text.replace("World", "Universe")
print("After replacement:", replaced_text)
# STRING CASE CONVERSION
sample = "hello, python!"
print(sample.capitalize())
print(sample.title())
print(sample.upper())
print(sample.lower())
print(sample.swapcase())
# STRING LENGTH
sample_text = "Hello, World!"
print("Length of sample_text:", len(sample_text))
# STRING COUNTING SUBSTRINGS
text = "banana"
count_a = text.count("a")
print("Number of 'a' in 'banana':", count_a)
# STRING INDEXING WITH find() AND index()
text = "Hello, World!"
index_W = text.index("W")
print("Index of 'W':", index_W)
# STRING FORMATTING WITH F-STRINGS
name = "Charlie"
age = 28
print(f"My name is {name} and I am {age} years old.")
pi = 3.14159
print(f"Value of pi up to 2 decimal places: {pi:.2f}")
# STRING FORMATTING WITH FORMAT METHOD
name = "Diana"
age = 32
print("My name is {} and I am {} years old.".format(name, age))
print("My name is {0} and I am {1} years old.".format(name
, age))
print("My name is {name} and I am {age} years old.".format(name=name, age=age))
# STRING FORMATTING WITH %
name = "Eve"
age = 29
print("My name is %s and I am %d years old." % (name, age))
pi = 3.14159
print("Value of pi up to 2 decimal places: %.2f" % pi)  
# STRING ESCAPE SEQUENCES IN FORMATTING
name = "Frank"
print("Hello, %s!\nWelcome to the world of Python." % name)