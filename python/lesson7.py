#OOP IN PYTHON
#CLASS DEFINITION
#what is class?
#A class is a blueprint for creating objects. It defines a set of attributes and methods that the created objects will have.
#what is object?
#An object is an instance of a class. It is created using the class blueprint and can have its own unique attributes and behaviors.
#BASIC CONCEPTS OF OOP
class Dog:
    #CLASS ATTRIBUTE
    species = "Canis familiaris"
    
    #INITIALIZER / CONSTRUCTOR
    def __init__(self, name, age):
        self.name = name  #INSTANCE ATTRIBUTE
        self.age = age    #INSTANCE ATTRIBUTE
    
    #METHOD DEFINITION
    def bark(self):
        return f"{self.name} says Woof!"
    
    def get_age(self):
        return f"{self.name} is {self.age} years old."
    
    def set_age(self, age):
        self.age = age
        return f"{self.name}'s age has been updated to {self.age}."
#CREATING OBJECTS
dog1 = Dog("Buddy", 3)
dog2 = Dog("Max", 5)    
#ACCESSING METHODS AND ATTRIBUTES
print(dog1.bark())
print(dog2.get_age())
print(dog1.set_age(4))
print(dog1.get_age())
#INHERITANCE
#Type of inheritance: single inheritance and multilevel inheritance
#python does not support multiple inheritance directly
#python supports hierarchical inheritance directly
class Puppy(Dog):
    def __init__(self, name, age, training_level):
        super().__init__(name, age)  #CALLING THE PARENT CLASS CONSTRUCTOR
        self.training_level = training_level  #NEW ATTRIBUTE FOR PUPPY CLASS
    
    def train(self):
        return f"{self.name} is at {self.training_level} training level."
#CREATING OBJECT OF SUBCLASS
puppy1 = Puppy("Charlie", 1, "Beginner")
print(puppy1.bark())
print(puppy1.train())
print(puppy1.get_age())
#METHOD OVERRIDING
#Overriding the bark method in Puppy class
class LoudDog(Dog):
    def bark(self):
        return f"{self.name} says WOOF WOOF!!!"
loud_dog1 = LoudDog("Rocky", 4)
print(loud_dog1.bark())
#ENCAPSULATION
class Cat:
    def __init__(self, name, age):
        self.__name = name  #PRIVATE ATTRIBUTE
        self.__age = age    #PRIVATE ATTRIBUTE
    
    def get_name(self):
        return self.__name
    
    def get_age(self):
        return self.__age
    
    def set_age(self, age):
        self.__age = age
        return f"{self.__name}'s age has been updated to {self.__age}."
cat1 = Cat("Whiskers", 2)
print(cat1.get_name())
print(cat1.get_age())
print(cat1.set_age(3))
print(cat1.get_age())
#POLYMORPHISM
#What is polymorphism?
#Polymorphism allows methods to do different things based on the object it is acting upon, even though they share the same name.
#Example of polymorphism with a function
def animal_sound(animal):
    print(animal.bark())
animal_sound(dog1)
animal_sound(loud_dog1)
#ABSTRACTION
#What is abstraction?
#Abstraction is the concept of hiding the complex implementation details and showing only the essential features of the object.
#Example of abstraction using abstract base class
#difference between interface and abstract class is that interface can have only abstract methods but abstract class can have both abstract and concrete methods
from abc import ABC, abstractmethod
class Animal(ABC):
    @abstractmethod
    def sound(self):
        pass
class Lion(Animal):
    def sound(self):
        return "Roar"
lion1 = Lion()
print(lion1.sound())
#INTERVIEW QUESTIONS OF OOP
print("Dog species:", dog1.species)
print("Is dog1 an instance of Dog?", isinstance(dog1, Dog))
print("Is puppy1 an instance of Dog?", isinstance(puppy1, Dog))
print("Is loud_dog1 an instance of LoudDog?", isinstance(loud_dog1, LoudDog))
print("Dog1 class:", dog1.__class__.__name__)
print("Puppy1 class:", puppy1.__class__.__name__)
print("LoudDog1 class:", loud_dog1.__class__.__name__)
print("Cat1 class:", cat1.__class__.__name__)
print("Lion1 class:", lion1.__class__.__name__)
print("Base classes of Puppy:", Puppy.__bases__)
print("Base classes of LoudDog:", LoudDog.__bases__)
print("Base classes of Lion:", Lion.__bases__)
print("Attributes of Dog:", dir(Dog))
print("Attributes of Cat:", dir(Cat))
print("Attributes of Lion:", dir(Lion))
print("Documentation of Dog class:", Dog.__doc__)
print("Documentation of Cat class:", Cat.__doc__)
print("Documentation of Lion class:", Lion.__doc__)
print("Documentation of bark method in Dog class:", Dog.bark.__doc__)
print("Documentation of sound method in Animal class:", Animal.sound.__doc__)
print("Memory address of dog1:", id(dog1))
print("Memory address of cat1:", id(cat1))
print("Memory address of lion1:", id(lion1))
print("Hash of dog1:", hash(dog1))
print("Hash of cat1:", hash(cat1))
print("Hash of lion1:", hash(lion1))
#DIR FUNCTION USAGE
print("Methods and attributes of dog1:", dir(dog1))
print("Methods and attributes of cat1:", dir(cat1))
print("Methods and attributes of lion1:", dir(lion1))
print("Methods and attributes of puppy1:", dir(puppy1))
print("Methods and attributes of loud_dog1:", dir(loud_dog1))
#USING SUPER() FUNCTION
print("Puppy1's species using super():", puppy1.species)
print("LoudDog1's species using super():", loud_dog1.species)
#CHECKING ABSTRACT BASE CLASS
print("Is Animal an abstract class?", issubclass(Lion, Animal))
print("Is Dog an abstract class?", issubclass(Dog, Animal))
print("Is Cat an abstract class?", issubclass(Cat, Animal))
print("Is Lion an instance of Animal?", isinstance(lion1, Animal))
print("Is Dog an instance of Animal?", isinstance(dog1, Animal))
print("Is Cat an instance of Animal?", isinstance(cat1, Animal))
#USING PROPERTY DECORATOR
#what is decorators in python?
#Decorators are a way to modify or enhance functions or methods without changing their actual code.
#Using property decorator to create getter and setter
#why use decorators?
#Decorators help in code reusability, separation of concerns, and enhance readability by abstracting common patterns.   
#give an example of property decorator in class
class Bird:
    def __init__(self, name):
        self._name = name  #PROTECTED ATTRIBUTE
    
    @property
    def name(self):
        return self._name
    
    @name.setter
    def name(self, value):
        self._name = value
bird1 = Bird("Parrot")
print("Bird name using property:", bird1.name)
bird1.name = "Sparrow"
print("Updated bird name using property:", bird1.name)
#USING __STR__ AND __REPR__ METHODS
#what is __str__ and __repr__ methods in python?
#__str__ is used to find the “informal” or nicely printable string representation of an object, while __repr__ is used to find the “official” string representation of an object that can be used to recreate the object.
class Fish: 
    def __init__(self, name):
        self.name = name
    
    def __str__(self):
        return f"Fish name: {self.name}"
    
    def __repr__(self):
        return f"Fish('{self.name}')"
fish1 = Fish("Goldfish")
print(fish1)            # Calls __str__
print(repr(fish1))     # Calls __repr__
print("Fish1 class:", fish1.__class__.__name__)
#USING CLASSMETHOD AND STATICMETHOD
#what is classmethod and staticmethod in python?
#A class method is a method that is bound to the class and not the instance of the
#class. It can access class variables and methods. A static method is 
#a method that does not receive an implicit first argument (neither self nor cls).
#  It behaves like a regular function but belongs to the class's namespace.
class MathOperations:
    @classmethod
    def add(cls, a, b):
        return a + b
    
    @staticmethod
    def multiply(a, b):
        return a * b
print("Class method add:", MathOperations.add(5, 10))
print("Static method multiply:", MathOperations.multiply(5, 10))
#USING MIXINS
#what is mixins in python?
#Mixins are a type of multiple inheritance where a class is used to provide additional functionality to
#another class without being a parent class of that class.

class WalkMixin:
    def walk(self):
        return f"{self.name} is walking."
class CatWithWalk(Cat, WalkMixin):
    pass
cat2 = CatWithWalk("Mittens", 4)
print(cat2.get_name())
print(cat2.walk())
#USING COMPOSITION
#what is composition in python?
#Composition is a design principle in which a class is composed of one or more objects from other classes,
#allowing for code reuse and modular design.
class Engine:
    def start(self):
        return "Engine started."
class Car:
    def __init__(self):
        self.engine = Engine()  #COMPOSITION
    
    def start_car(self):
        return self.engine.start()
car1 = Car()
print(car1.start_car())
#USING MULTIPLE INHERITANCE
class FlyingMixin:
    def fly(self):
        return f"{self.name} is flying."
class FlyingDog(Dog, FlyingMixin):
    pass
flying_dog1 = FlyingDog("Sky", 2)
print(flying_dog1.bark())
print(flying_dog1.fly())
#USING DATACLASSES
#what is dataclasses in python?
#Dataclasses are a decorator and functions for automatically adding special methods to user-defined classes.
from dataclasses import dataclass
@dataclass
class Person:
    name: str
    age: int
person1 = Person("Alice", 30)
print("Person name:", person1.name)
print("Person age:", person1.age)
#USING ENUMERATIONS
from enum import Enum
class Color(Enum):
    RED = 1
    GREEN = 2
    BLUE = 3
print("Color RED:", Color.RED)
print("Color GREEN:", Color.GREEN)
print("Color BLUE:", Color.BLUE)
#USING SLOTS TO RESTRICT ATTRIBUTES
#what is __slots__ in python?
#__slots__ is used to explicitly declare data members (like attributes) and deny 
# the creation of __dict__ and __weakref__ for the class.

class Point:
    __slots__ = ['x', 'y']
    
    def __init__(self, x, y):
        self.x = x
        self.y = y
point1 = Point(10, 20)
print("Point coordinates:", point1.x, point1.y)
# The following line would raise an AttributeError
# point1.z = 30
#USING WEAK REFERENCES
#what is weakref in python?
#A weak reference is a reference to an object that does not prevent that object from being garbage collected.
import weakref
class Node:
    def __init__(self, value):
        self.value = value
node1 = Node(10)
weak_node_ref = weakref.ref(node1)
print("Node value via weak reference:", weak_node_ref().value)
del node1
print("Node after deletion:", weak_node_ref())
#USING METACLASSES
#what is metaclasses in python?
#A metaclass is a class of a class that defines how a class behaves. A class is an instance of a metaclass.
class Meta(type):
    def __new__(cls, name, bases, attrs):
        attrs['class_name'] = name
        return super().__new__(cls, name, bases, attrs)
class SampleClass(metaclass=Meta):
    pass
sample = SampleClass()
print("SampleClass name from metaclass:", sample.class_name)
#USING ABSTRACT PROPERTIES
#what is abstract property in python?
#An abstract property is a property that is declared in an abstract base class and must be implemented
#by any concrete subclass.
class Shape(ABC):
    @property
    @abstractmethod
    def area(self):
        pass
class Square(Shape):
    def __init__(self, side):
        self.side = side
    
    @property
    def area(self):
        return self.side * self.side
square1 = Square(4)
print("Square area:", square1.area)
#USING METHOD RESOLUTION ORDER (MRO)
#what is MRO in python?
#MRO is the order in which base classes are searched when executing a method. 
# It is important in multiple inheritance scenarios.
class A:
    def who_am_i(self):
        return "I am A"
class B(A):
    def who_am_i(self):
        return "I am B"
class C(A):
    def who_am_i(self):
        return "I am C"
class D(B, C):
    pass
d1 = D()
print(d1.who_am_i())
print("Method Resolution Order for class D:", D.__mro__)
#USING COMPARISON METHODS
class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height
    
    def area(self):
        return self.width * self.height
    
    def __eq__(self, other):
        return self.area() == other.area()
    
    def __lt__(self, other):
        return self.area() < other.area()
rect1 = Rectangle(4, 5)
rect2 = Rectangle(2, 10)
print("Are rect1 and rect2 equal in area?", rect1 == rect2)
print("Is rect1 smaller than rect2?", rect1 < rect2)
#USING CONTEXT MANAGERS IN CLASSES
# what is context manager in python?
#A context manager is a construct that allows for the setup and teardown of resources,
# ensuring that resources are properly managed.
# what is with statement in python?
#The with statement is used to wrap the execution of a block of code within methods defined by
#a context manager.
class FileHandler:
    def __init__(self, filename, mode):
        self.filename = filename
        self.mode = mode
        self.file = None
    
    def __enter__(self):
        self.file = open(self.filename, self.mode)
        return self.file
    
    def __exit__(self, exc_type, exc_value, traceback):
        if self.file:
            self.file.close()
with FileHandler("sample.txt", "w") as f:
    f.write("Hello, World!")
print("File written using custom context manager.")
#USING TYPE HINTS IN CLASSES
class Employee:
    def __init__(self, name: str, id: int):
        self.name: str = name
        self.id: int = id
    
    def get_details(self) -> str:
        return f"Employee Name: {self.name}, ID: {self.id}"
emp1 = Employee("John", 101)
print(emp1.get_details())
#USING GENERICS IN CLASSES
from typing import TypeVar, Generic, List
T = TypeVar('T')
class Stack(Generic[T]):
    def __init__(self):
        self.items: List[T] = []
    # whats does this -> mean and None in def push(self, item: T) -> None:
    #The -> None in the method definition indicates that the method does not return any value.
    def push(self, item: T) -> None:
        self.items.append(item)
    
    def pop(self) -> T:
        return self.items.pop()
int_stack = Stack[int]()
int_stack.push(1)
int_stack.push(2)
print("Popped item from int_stack:", int_stack.pop())
str_stack = Stack[str]()
str_stack.push("Hello")
str_stack.push("World")
print("Popped item from str_stack:", str_stack.pop())
#USING DATACLASS FEATURES
from dataclasses import field
@dataclass
class Book:
    title: str
    author: str
    pages: int = field(default=100)
book1 = Book("Python Programming", "Alice", 250)
book2 = Book("Learning Java", "Bob")
print("Book1:", book1)
print("Book2:", book2)
#INTERVIEW QUESTIONS OF OOP ADVANCED
print("Is Puppy a subclass of Dog?", issubclass(Puppy, Dog))
print("Is LoudDog a subclass of Dog?", issubclass(LoudDog, Dog))
print("Is CatWithWalk a subclass of Cat?", issubclass(CatWithWalk, Cat))
print("Is FlyingDog a subclass of Dog?", issubclass(FlyingDog, Dog))
print("Is Square a subclass of Shape?", issubclass(Square, Shape))
print("Is Rectangle a subclass of object?", issubclass(Rectangle, object))
print("Memory address of puppy1:", id(puppy1))
print("Memory address of loud_dog1:", id(loud_dog1))
print("Memory address of cat2:", id(cat2))
print("Memory address of flying_dog1:", id(flying_dog1))
print("Memory address of square1:", id(square1))
print("Memory address of rect1:", id(rect1))
print("Hash of puppy1:", hash(puppy1))
print("Hash of loud_dog1:", hash(loud_dog1))
print("Hash of cat2:", hash(cat2))
print("Hash of flying_dog1:", hash(flying_dog1))
print("Hash of square1:", hash(square1))
print("Hash of rect1:", hash(rect1))
print("Attributes of Puppy class:", dir(Puppy))
print("Attributes of LoudDog class:", dir(LoudDog))
print("Attributes of CatWithWalk class:", dir(CatWithWalk))
print("Attributes of FlyingDog class:", dir(FlyingDog))
print("Attributes of Square class:", dir(Square))
print("Attributes of Rectangle class:", dir(Rectangle))
print("Documentation of Puppy class:", Puppy.__doc__)
print("Documentation of LoudDog class:", LoudDog.__doc__)
print("Documentation of CatWithWalk class:", CatWithWalk.__doc__)
print("Documentation of FlyingDog class:", FlyingDog.__doc__)
print("Documentation of Square class:", Square.__doc__)
print("Documentation of Rectangle class:", Rectangle.__doc__)   
print("Documentation of train method in Puppy class:", Puppy.train.__doc__)
print("Documentation of fly method in FlyingMixin class:", FlyingMixin.fly.__doc__)
print("Documentation of area property in Shape class:", Shape.area.__doc__)
print("Memory address of MathOperations class:", id(MathOperations))
print("Hash of MathOperations class:", hash(MathOperations))
print("Attributes of MathOperations class:", dir(MathOperations))
print("Documentation of MathOperations class:", MathOperations.__doc__)
print("Documentation of add classmethod in MathOperations class:", MathOperations.add.__doc__)
print("Documentation of multiply staticmethod in MathOperations class:", MathOperations.multiply.__doc__)
#USING PYTHON BUILT-IN FUNCTIONS WITH OOP
print("Using getattr to get name of dog1:", getattr(dog1, 'name'))
setattr(dog1, 'age', 6)
print("Using getattr to get updated age of dog1:", getattr(dog1, 'age'))
print("Using hasattr to check if cat1 has attribute '_Cat__name':", hasattr(cat1, '_Cat__name'))
print("Using isinstance to check if puppy1 is instance of Dog:", isinstance(puppy1, Dog))
print("Using issubclass to check if LoudDog is subclass of Dog:", issubclass(LoudDog, Dog))
print("Using dir to list attributes of lion1:", dir(lion1))
print("Using type to get class of flying_dog1:", type(flying_dog1))
print("Using id to get memory address of emp1:", id(emp1))
print("Using hash to get hash of emp1:", hash(emp1))
#USING PYTHON MAGIC METHODS IN OOP
class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    
    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)
    
    def __sub__(self, other):
        return Vector(self.x - other.x, self.y - other.y)
    
    def __repr__(self):
        return f"Vector({self.x}, {self.y})"
v1 = Vector(2, 3)
v2 = Vector(5, 7)
v3 = v1 + v2
v4 = v2 - v1
print("Vector addition v1 + v2:", v3)
print("Vector subtraction v2 - v1:", v4)
#USING PYTHON PROPERTY DECORATOR IN OOP ADVANCED
class Temperature:
    def __init__(self, celsius):
        self._celsius = celsius
    
    @property
    def celsius(self):
        return self._celsius
    
    @celsius.setter
    def celsius(self, value):
        self._celsius = value
    
    @property
    def fahrenheit(self):
        return (self._celsius * 9/5) + 32
temp = Temperature(25)
print("Temperature in Celsius:", temp.celsius)
print("Temperature in Fahrenheit:", temp.fahrenheit)
temp.celsius = 30
print("Updated Temperature in Celsius:", temp.celsius)
print("Updated Temperature in Fahrenheit:", temp.fahrenheit)
#USING PYTHON CONTEXT MANAGERS IN OOP ADVANCED
class DatabaseConnection:
    def __init__(self, db_name):
        self.db_name = db_name
        self.connection = None
    
    def __enter__(self):
        self.connection = f"Connection to {self.db_name} established."
        return self.connection
    
    def __exit__(self, exc_type, exc_value, traceback):
        self.connection = None
        print(f"Connection to {self.db_name} closed.")
with DatabaseConnection("TestDB") as conn:
    print(conn)
#INTERVIEW QUESTIONS OF OOP EXPERT
print("Using getattr to get training_level of puppy1:", getattr(puppy1, 'training_level'))
setattr(puppy1, 'training_level', 'Intermediate')
print("Using getattr to get updated training_level of puppy1:", getattr(puppy1, 'training_level'))
print("Using hasattr to check if loud_dog1 has method 'fly':", hasattr(loud_dog1, 'fly'))
print("Using isinstance to check if cat2 is instance of WalkMixin:", isinstance(cat2, WalkMixin))
print("Using issubclass to check if FlyingDog is subclass of FlyingMixin:", issubclass(FlyingDog, FlyingMixin))
print("Using dir to list attributes of Temperature class:", dir(Temperature))
print("Using type to get class of temp object:", type(temp))
print("Using id to get memory address of temp object:", id(temp))
print("Using hash to get hash of temp object:", hash(temp))
print("Using magic method __add__ to add two Vector objects:", v1 + v2)
print("Using magic method __sub__ to subtract two Vector objects:", v2 - v1)
print("Using property decorator to get fahrenheit of temp object:", temp.fahrenheit)
print("Using context manager to connect to database:")
with DatabaseConnection("ProdDB") as conn:
    print(conn)
# End of OOP in Python lesson  