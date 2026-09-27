# Object-Oriented Programming (OOPs) in Python — Complete Guide

> Everything you need to know to explain OOPs confidently in interviews.

---

## Table of Contents

1. [Classes and Objects](#1-classes-and-objects)
2. [The 4 Pillars of OOPs](#2-the-4-pillars-of-oops)
   - Encapsulation
   - Abstraction
   - Inheritance
   - Polymorphism
3. [Constructors and Destructors](#3-constructors-and-destructors)
4. [Instance vs Class vs Static Variables](#4-instance-vs-class-vs-static-variables)
5. [Instance vs Class vs Static Methods](#5-instance-vs-class-vs-static-methods)
6. [Magic / Dunder Methods](#6-magic--dunder-methods)
7. [Properties and Getters/Setters](#7-properties-and-getterssetters)
8. [Inheritance in Depth](#8-inheritance-in-depth)
9. [Method Resolution Order (MRO)](#9-method-resolution-order-mro)
10. [Abstract Classes and Interfaces](#10-abstract-classes-and-interfaces)
11. [Dataclasses](#11-dataclasses)
12. [Slots](#12-slots)
13. [Compositions vs Aggregation](#13-composition-vs-aggregation)
14. [Design Patterns in Python](#14-design-patterns-in-python)
15. [Encapsulation Details](#15-encapsulation-details)
16. [Interview Q&A](#16-interview-qa)

---

## 1. Classes and Objects

### What is a Class?
A **class** is a blueprint or template for creating objects. It defines the attributes (data) and methods (behavior) that all objects of that class will have.

### What is an Object?
An **object** is an instance of a class. When you create an object, Python allocates memory for it and calls the constructor.

### Basic Syntax

```python
class Dog:
    # Class attribute (shared by all instances)
    species = "Canis familiaris"

    # Constructor (__init__ is the constructor in Python)
    def __init__(self, name, age, breed):
        # Instance attributes (unique to each instance)
        self.name = name
        self.age = age
        self.breed = breed

    # Instance method
    def bark(self):
        return f"{self.name} says Woof!"

    def get_info(self):
        return f"{self.name} is {self.age} years old, breed: {self.breed}"

# Creating objects (instances)
dog1 = Dog("Buddy", 3, "Golden Retriever")
dog2 = Dog("Max", 5, "German Shepherd")

print(dog1.bark())        # Buddy says Woof!
print(dog2.get_info())    # Max is 5 years old, breed: German Shepherd
print(dog1.species)       # Canis familiaris (shared attribute)
```

### How Python Creates an Object

When you call `Dog("Buddy", 3, "Golden Retriever")`:

1. **`__new__`** is called first — creates the object in memory
2. **`__init__`** is called next — initializes the object's attributes
3. The object is returned to the caller

```python
class Dog:
    def __new__(cls, *args, **kwargs):
        print("1. __new__ called — creating object")
        instance = super().__new__(cls)
        return instance

    def __init__(self, name):
        print("2. __init__ called — initializing object")
        self.name = name

dog = Dog("Buddy")
# Output:
# 1. __new__ called — creating object
# 2. __init__ called — initializing object
```

### Important: `self` Explained

`self` is a reference to the **current instance** of the class. It's how an object accesses its own attributes and methods.

```python
class Person:
    def __init__(self, name):
        self.name = name  # self.name is an instance attribute

    def greet(self):
        return f"Hello, I am {self.name}"

p = Person("Alice")
print(p.greet())  # Works — Python automatically passes 'p' as 'self'
print(Person.greet(p))  # Same thing — explicit passing
```

**Key point:** When you call `p.greet()`, Python translates it to `Person.greet(p)`. The `self` parameter is passed automatically.

### Accessing Attributes

```python
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

s = Student("Rahul", 85)

# Direct access (Python has NO access modifiers — everything is public by default)
print(s.name)      # Rahul
print(s.marks)     # 85

# Modify attributes
s.marks = 90       # Works — no getter/setter needed

# Check if attribute exists
print(hasattr(s, 'name'))    # True
print(hasattr(s, 'age'))     # False

# Get attribute safely
print(getattr(s, 'name', 'Default'))    # Rahul
print(getattr(s, 'age', 'Default'))     # Default

# Set attribute
setattr(s, 'age', 20)
print(s.age)     # 20
```

---

## 2. The 4 Pillars of OOPs

### 2.1 Encapsulation

**Encapsulation** means bundling data (attributes) and methods that operate on that data into a single unit (class), and restricting direct access to some components.

#### Why It Matters
- Protects data from accidental modification
- Controls how data is accessed and modified
- Makes code easier to maintain and debug

#### Python's Approach to Access Control

Python doesn't have `public`, `private`, `protected` keywords like Java/C++. Instead, it uses **naming conventions**:

```python
class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner            # Public — anyone can access
        self._balance = balance       # Protected — convention says "internal use"
        self.__pin = 1234             # Private — name mangling applies

    def deposit(self, amount):
        if amount > 0:
            self._balance += amount
            return True
        return False

    def withdraw(self, amount, pin):
        if pin != self.__pin:
            print("Invalid PIN!")
            return False
        if 0 < amount <= self._balance:
            self._balance -= amount
            return True
        print("Insufficient funds!")
        return False

    def get_balance(self):
        return self._balance

account = BankAccount("Alice", 10000)
print(account.owner)           # ✅ Alice — public, works fine
print(account._balance)        # ⚠️ 10000 — works but convention says don't
# print(account.__pin)         # ❌ AttributeError — name mangling!
print(account._BankAccount__pin)  # ⚠️ 1234 — but you CAN access with name mangling

account.deposit(5000)          # ✅ Deposit works through method
account.withdraw(2000, 1234)   # ✅ Withdraw works through method with PIN check
```

#### Name Mangling

When you prefix an attribute with `__` (double underscore), Python mangles the name:

```python
class Test:
    def __init__(self):
        self.__secret = "hidden"

t = Test()
# print(t.__secret)        # AttributeError
print(t._Test__secret)     # "hidden" — name is mangled to _ClassName__attribute
```

**Important:** Name mangling is NOT true security — it's just a convention to prevent accidental access. Determined programmers can still access it.

#### The `__dict__` Attribute

Every object has a `__dict__` that stores all its attributes:

```python
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

p = Person("Alice", 30)
print(p.__dict__)  # {'name': 'Alice', 'age': 30}
```

#### Encapsulation with Getters and Setters (Pythonic Way)

```python
class Circle:
    def __init__(self, radius):
        self._radius = radius  # protected attribute

    @property
    def radius(self):
        """Getter — accessed like an attribute, not a method call"""
        return self._radius

    @radius.setter
    def radius(self, value):
        """Setter — called when you assign to radius"""
        if value < 0:
            raise ValueError("Radius cannot be negative!")
        self._radius = value

    @property
    def area(self):
        """Computed property — no setter, read-only"""
        import math
        return math.pi * self._radius ** 2

c = Circle(5)
print(c.radius)     # 5 — calls the getter
print(c.area)       # 78.54 — computed on the fly
c.radius = 10       # calls the setter
# c.radius = -1     # ValueError: Radius cannot be negative!
# c.area = 50       # AttributeError: can't set attribute (read-only)
```

---

### 2.2 Abstraction

**Abstraction** means hiding the complex implementation details and showing only the essential features of the object.

#### Abstract Classes in Python

Python uses `abc` (Abstract Base Class) module for abstraction:

```python
from abc import ABC, abstractmethod

class Shape(ABC):
    """Abstract class — cannot be instantiated"""

    @abstractmethod
    def area(self):
        """Must be implemented by subclasses"""
        pass

    @abstractmethod
    def perimeter(self):
        """Must be implemented by subclasses"""
        pass

    def describe(self):
        """Concrete method — available to all subclasses"""
        return f"A {self.__class__.__name__} with area {self.area():.2f}"

# shape = Shape()  # ❌ TypeError: Can't instantiate abstract class

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        import math
        return math.pi * self.radius ** 2

    def perimeter(self):
        import math
        return 2 * math.pi * self.radius

class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)

# Both subclasses MUST implement area() and perimeter()
c = Circle(5)
r = Rectangle(4, 6)
print(c.describe())  # A Circle with area 78.54
print(r.describe())  # A Rectangle with area 24.00
```

#### Abstract Properties

```python
from abc import ABC, abstractmethod

class Vehicle(ABC):
    @property
    @abstractmethod
    def max_speed(self):
        pass

    @property
    @abstractmethod
    def fuel_type(self):
        pass

class Car(Vehicle):
    def __init__(self, speed, fuel):
        self._max_speed = speed
        self._fuel_type = fuel

    @property
    def max_speed(self):
        return self._max_speed

    @property
    def fuel_type(self):
        return self._fuel_type

car = Car(200, "Petrol")
print(car.max_speed)   # 200
print(car.fuel_type)   # Petrol
```

#### Duck Typing (Python's Way of Abstraction)

Python follows "duck typing" — if it walks like a duck and quacks like a duck, it's a duck. You don't need inheritance for polymorphism:

```python
class Duck:
    def speak(self):
        return "Quack!"

class Dog:
    def speak(self):
        return "Woof!"

class Cat:
    def speak(self):
        return "Meow!"

# No inheritance needed — just implement the same method
def make_it_speak(animal):
    print(animal.speak())

make_it_speak(Duck())   # Quack!
make_it_speak(Dog())    # Woof!
make_it_speak(Cat())    # Meow!
```

---

### 2.3 Inheritance

**Inheritance** allows a class (child/subclass) to inherit attributes and methods from another class (parent/superclass).

#### Single Inheritance

```python
class Animal:
    def __init__(self, name, sound):
        self.name = name
        self.sound = sound

    def speak(self):
        return f"{self.name} says {self.sound}"

    def __repr__(self):
        return f"Animal('{self.name}', '{self.sound}')"

class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name, sound="Woof!")  # Call parent constructor
        self.breed = breed  # Add new attribute

    def fetch(self, item):
        return f"{self.name} fetches the {item}"

class Puppy(Dog):
    def __init__(self, name, breed):
        super().__init__(name, breed)
        self.energy = 100

    def play(self):
        self.energy -= 10
        return f"{self.name} plays! Energy: {self.energy}"

# Usage
dog = Dog("Buddy", "Golden Retriever")
print(dog.speak())          # Buddy says Woof!    — inherited from Animal
print(dog.fetch("ball"))    # Buddy fetches the ball — Dog's own method
print(dog.breed)            # Golden Retriever — Dog's own attribute

puppy = Puppy("Max", "Labrador")
print(puppy.speak())        # Max says Woof! — inherited from Animal → Dog
print(puppy.play())         # Max plays! Energy: 90 — Puppy's own method
```

#### `super()` Explained

`super()` returns a proxy object that delegates method calls to the parent class:

```python
class Parent:
    def greet(self):
        return "Hello from Parent"

class Child(Parent):
    def greet(self):
        # super().greet() calls Parent's version
        parent_msg = super().greet()
        return f"{parent_msg} → and Hello from Child"

c = Child()
print(c.greet())
# Hello from Parent → and Hello from Child
```

#### `super()` in `__init__` (Critical to Understand)

```python
class Base:
    def __init__(self, x):
        self.x = x
        print(f"Base.__init__ called with x={x}")

class Middle(Base):
    def __init__(self, x, y):
        super().__init__(x)  # Pass x to Base's __init__
        self.y = y
        print(f"Middle.__init__ called with y={y}")

class Top(Middle):
    def __init__(self, x, y, z):
        super().__init__(x, y)  # Pass x and y to Middle's __init__
        self.z = z
        print(f"Top.__init__ called with z={z}")

t = Top(1, 2, 3)
# Output (order matters!):
# Base.__init__ called with x=1
# Middle.__init__ called with y=2
# Top.__init__ called with z=3
```

#### Multiple Inheritance

```python
class Flyer:
    def __init__(self):
        self.can_fly = True

    def fly(self):
        return "I can fly!"

class Swimmer:
    def __init__(self):
        self.can_swim = True

    def swim(self):
        return "I can swim!"

class Duck(Flyer, Swimmer):  # Inherits from both
    def __init__(self):
        Flyer.__init__(self)
        Swimmer.__init__(self)

    def speak(self):
        return "Quack!"

duck = Duck()
print(duck.fly())   # I can fly!
print(duck.swim())  # I can swim!
print(duck.speak()) # Quack!
```

---

### 2.4 Polymorphism

**Polymorphism** means "many forms" — same interface, different implementations.

#### Method Overriding

```python
class Vehicle:
    def start(self):
        return "Vehicle starting..."

    def stop(self):
        return "Vehicle stopping..."

class Car(Vehicle):
    def start(self):  # Override parent method
        return "Car engine starting with key..."

class ElectricCar(Car):
    def start(self):  # Override again
        return "Electric car starting silently..."

class Motorcycle(Vehicle):
    def start(self):
        return "Motorcycle kick-starting..."

def start_vehicle(vehicle):
    """Same function works for ALL vehicle types — polymorphism!"""
    print(vehicle.start())

# Polymorphism in action
vehicles = [Vehicle(), Car(), ElectricCar(), Motorcycle()]
for v in vehicles:
    start_vehicle(v)
# Vehicle starting...
# Car engine starting with key...
# Electric car starting silently...
# Motorcycle kick-starting...
```

#### Operator Overloading (via Magic Methods)

```python
class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        """Overload + operator"""
        return Vector(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        """Overload - operator"""
        return Vector(self.x - other.x, self.y - other.y)

    def __mul__(self, scalar):
        """Overload * operator"""
        return Vector(self.x * scalar, self.y * scalar)

    def __eq__(self, other):
        """Overload == operator"""
        return self.x == other.x and self.y == other.y

    def __repr__(self):
        return f"Vector({self.x}, {self.y})"

    def __abs__(self):
        """Overload abs() function"""
        return (self.x ** 2 + self.y ** 2) ** 0.5

v1 = Vector(2, 3)
v2 = Vector(1, 1)

print(v1 + v2)      # Vector(3, 4)    — uses __add__
print(v1 - v2)      # Vector(1, 2)    — uses __sub__
print(v1 * 3)       # Vector(6, 9)    — uses __mul__
print(v1 == v2)     # False           — uses __eq__
print(abs(v1))      # 3.605...        — uses __abs__
```

#### Polymorphism with Built-in Functions

```python
class Cat:
    def __len__(self):
        return 9  # 9 lives

    def __str__(self):
        return "I am a cat"

    def __bool__(self):
        return True

cat = Cat()
print(len(cat))     # 9 — polymorphism with len()
print(str(cat))     # I am a cat — polymorphism with str()
print(bool(cat))    # True — polymorphism with bool()
```

---

## 3. Constructors and Destructors

### `__new__` vs `__init__`

```python
class Singleton:
    _instance = None

    def __new__(cls, *args, **kwargs):
        """Called BEFORE __init__. Creates the object."""
        if cls._instance is None:
            print("Creating new instance")
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self, value):
        """Called AFTER __new__. Initializes the object."""
        self.value = value
        print(f"Initializing with value={value}")

# Singleton pattern — only one instance ever exists
s1 = Singleton(10)
# Output:
# Creating new instance
# Initializing with value=10

s2 = Singleton(20)
# Output:
# Initializing with value=20

print(s1 is s2)     # True — same object!
print(s1.value)     # 20 — overwritten by s2's init
```

### Destructors (`__del__`)

```python
class Resource:
    def __init__(self, name):
        self.name = name
        print(f"Resource '{self.name}' acquired")

    def __del__(self):
        """Called when object is garbage collected"""
        print(f"Resource '{self.name}' released")

# Usage
r = Resource("File")
del r  # Resource 'File' released
```

**Important:** `__del__` is NOT guaranteed to be called immediately or at all. Use context managers (`with` statement) instead for resource management:

```python
class DatabaseConnection:
    def __init__(self, url):
        self.url = url
        print(f"Connecting to {url}")

    def __enter__(self):
        """Called when entering 'with' block"""
        print("Connection established")
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        """Called when exiting 'with' block — ALWAYS runs"""
        print("Connection closed")
        return False  # Don't suppress exceptions

    def query(self, sql):
        return f"Executing: {sql}"

# Context manager pattern — guaranteed cleanup
with DatabaseConnection("postgres://localhost/mydb") as db:
    print(db.query("SELECT * FROM users"))
# Output:
# Connecting to postgres://localhost/mydb
# Connection established
# Executing: SELECT * FROM users
# Connection closed
```

---

## 4. Instance vs Class vs Static Variables

```python
class Employee:
    # Class variable — shared by ALL instances
    company_name = "TechCorp"
    employee_count = 0

    def __init__(self, name, salary):
        # Instance variables — unique to each instance
        self.name = name
        self.salary = salary
        Employee.employee_count += 1  # Modify class variable via class name

    def display(self):
        # Instance method can access both instance and class variables
        return f"{self.name} works at {Employee.company_name}, salary: ${self.salary}"

# Create instances
e1 = Employee("Alice", 80000)
e2 = Employee("Bob", 90000)

# Instance variables — each object has its own copy
print(e1.name)      # Alice
print(e2.name)      # Bob
print(e1.salary)    # 80000

# Class variable — shared by all instances
print(Employee.company_name)  # TechCorp
print(Employee.employee_count)  # 2

# WARNING: Modifying class variable via instance creates a NEW instance variable
e1.company_name = "NewCorp"  # Creates a NEW instance variable shadowing the class variable!
print(e1.company_name)       # NewCorp (instance variable)
print(e2.company_name)       # TechCorp (still uses class variable)
print(Employee.company_name) # TechCorp (unchanged)

# To truly modify class variable, use the class name
Employee.company_name = "GlobalCorp"
print(e1.company_name)       # GlobalCorp (instance variable still shadows!)
print(e2.company_name)       # GlobalCorp (class variable changed)
```

### Visual Explanation

```
┌─────────────────────────────────────────────────────┐
│                  CLASS: Employee                    │
│  ┌───────────────────────────────────────────────┐  │
│  │  company_name = "GlobalCorp"  (class var)     │  │
│  │  employee_count = 2            (class var)     │  │
│  └───────────────────────────────────────────────┘  │
│                                                     │
│  ┌─────────────┐          ┌─────────────┐          │
│  │  e1          │          │  e2          │          │
│  │  name: Alice │          │  name: Bob   │          │
│  │  salary: 80k │          │  salary: 90k │          │
│  │  company_name│ ← new!   │  (no shadow) │          │
│  │  "NewCorp"   │          │              │          │
│  └─────────────┘          └─────────────┘          │
└─────────────────────────────────────────────────────┘
```

---

## 5. Instance vs Class vs Static Methods

```python
class MyClass:
    class_var = "I am a class variable"

    def instance_method(self):
        """Has access to self (instance) and cls (through self.__class__)"""
        return f"Instance method called on {self}"

    @classmethod
    def class_method(cls):
        """Has access to cls (the class), NOT self (the instance)"""
        return f"Class method called on {cls.__name__}, class_var: {cls.class_var}"

    @staticmethod
    def static_method():
        """No access to self or cls — just a regular function inside a class"""
        return "Static method called — no access to instance or class"

# Instance method — needs an instance
obj = MyClass()
print(obj.instance_method())   # Instance method called on <__main__.MyClass object>

# Class method — called on the class (or instance)
print(MyClass.class_method())  # Class method called on MyClass, class_var: I am a class variable
print(obj.class_method())      # Same — Python uses obj.__class__ as cls

# Static method — called on class or instance, no special access
print(MyClass.static_method()) # Static method called — no access to instance or class
print(obj.static_method())     # Same
```

### When to Use What

| Method Type | Use When | Example |
|-------------|----------|---------|
| Instance method | Needs to access/modify instance data | `self.name`, `self.calculate()` |
| Class method | Factory method, class-level operations | Alternative constructors, counting instances |
| Static method | Utility function related to the class but doesn't need instance/class | Validation, helper functions |

### Factory Method Pattern (Class Methods)

```python
class Date:
    def __init__(self, year, month, day):
        self.year = year
        self.month = month
        self.day = day

    def __repr__(self):
        return f"Date({self.year}, {self.month}, {self.day})"

    @classmethod
    def from_string(cls, date_string):
        """Factory method — creates Date from a string"""
        year, month, day = map(int, date_string.split('-'))
        return cls(year, month, day)  # cls() is same as Date()

    @classmethod
    def today(cls):
        """Factory method — creates Date from today's date"""
        from datetime import date
        d = date.today()
        return cls(d.year, d.month, d.day)

# Different ways to create the same object
d1 = Date(2024, 3, 15)
d2 = Date.from_string("2024-03-15")
d3 = Date.today()

print(d1)  # Date(2024, 3, 15)
print(d2)  # Date(2024, 3, 15)
print(d3)  # Date(2026, 8, 28)  (today's date)
```

---

## 6. Magic / Dunder Methods

Magic methods (double underscore methods) let you define how your objects behave with built-in Python operations.

### Complete Reference

```python
class Book:
    def __init__(self, title, author, pages, price):
        """Constructor — called when creating an object"""
        self.title = title
        self.author = author
        self.pages = pages
        self.price = price

    def __str__(self):
        """Human-readable string (for print(), str(), f-strings)"""
        return f"'{self.title}' by {self.author}"

    def __repr__(self):
        """Developer string (for debugging, REPL) — should be unambiguous"""
        return f"Book('{self.title}', '{self.author}', {self.pages}, {self.price})"

    def __len__(self):
        """Called by len()"""
        return self.pages

    def __del__(self):
        """Destructor — called when garbage collected"""
        pass

    def __add__(self, other):
        """Called by + operator"""
        return self.price + other.price

    def __sub__(self, other):
        """Called by - operator"""
        return self.price - other.price

    def __mul__(self, other):
        """Called by * operator"""
        return self.price * other

    def __eq__(self, other):
        """Called by == operator"""
        return self.title == other.title and self.author == other.author

    def __lt__(self, other):
        """Called by < operator"""
        return self.price < other.price

    def __le__(self, other):
        """Called by <= operator"""
        return self.price <= other.price

    def __gt__(self, other):
        """Called by > operator"""
        return self.price > other.price

    def __ge__(self, other):
        """Called by >= operator"""
        return self.price >= other.price

    def __ne__(self, other):
        """Called by != operator"""
        return not self.__eq__(other)

    def __hash__(self):
        """Called by hash() — makes object usable as dict key or in set"""
        return hash((self.title, self.author))

    def __bool__(self):
        """Called by bool() and if/while statements"""
        return self.pages > 0

    def __contains__(self, item):
        """Called by 'in' operator"""
        return item.lower() in self.title.lower()

    def __getitem__(self, index):
        """Called by indexing: obj[key]"""
        if index == 0:
            return self.title
        elif index == 1:
            return self.author
        raise IndexError("Book index out of range")

    def __setitem__(self, index, value):
        """Called by assignment: obj[key] = value"""
        if index == 0:
            self.title = value
        elif index == 1:
            self.author = value

    def __iter__(self):
        """Makes object iterable (for loops, list(), etc.)"""
        yield self.title
        yield self.author

    def __call__(self, times=1):
        """Makes object callable like a function"""
        return f"{'📖 ' * times}Reading {self.title}..."

    def __enter__(self):
        """Context manager — entering 'with' block"""
        print(f"Opening book: {self.title}")
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager — exiting 'with' block"""
        print(f"Closing book: {self.title}")
        return False

# Demonstrate all magic methods
book1 = Book("Python Crash Course", "Eric Matthes", 544, 35.99)
book2 = Book("Clean Code", "Robert Martin", 464, 42.50)

# __str__ and __repr__
print(book1)             # 'Python Crash Course' by Eric Matthes
print(repr(book1))       # Book('Python Crash Course', 'Eric Matthes', 544, 35.99)

# __len__
print(len(book1))        # 544

# __add__, __sub__, __mul__
print(book1 + book2)     # 78.49
print(book2 - book1)     # 6.51
print(book1 * 3)         # 107.97

# Comparison operators
print(book1 < book2)     # True (35.99 < 42.50)
print(book1 >= book2)    # False

# __eq__
print(book1 == book1)    # True
print(book1 == book2)    # False

# __contains__
print("Crash" in book1)  # True

# __getitem__
print(book1[0])          # Python Crash Course
print(book1[1])          # Eric Matthes

# __iter__
for item in book1:
    print(item)
# Python Crash Course
# Eric Matthes

# __call__
print(book1(3))          # 📖 📖 📖 Reading Python Crash Course...

# Context manager
with Book("1984", "George Orwell", 328, 15.99) as b:
    print(f"Reading {b.title}")
# Opening book: 1984
# Reading 1984
# Closing book: 1984
```

### Quick Reference Table

| Method | When Called | Example |
|--------|-----------|---------|
| `__init__` | Object creation | `obj = MyClass()` |
| `__new__` | Before `__init__` | `super().__new__(cls)` |
| `__del__` | Garbage collection | `del obj` |
| `__str__` | `print()`, `str()`, f-string | `print(obj)` |
| `__repr__` | `repr()`, REPL, debugging | `repr(obj)` |
| `__len__` | `len()` | `len(obj)` |
| `__add__` | `+` | `obj1 + obj2` |
| `__sub__` | `-` | `obj1 - obj2` |
| `__mul__` | `*` | `obj1 * obj2` |
| `__eq__` | `==` | `obj1 == obj2` |
| `__lt__` | `<` | `obj1 < obj2` |
| `__getitem__` | `obj[key]` | `obj[0]` |
| `__setitem__` | `obj[key] = val` | `obj[0] = "x"` |
| `__contains__` | `in` | `"x" in obj` |
| `__iter__` | `for x in obj` | `for x in obj` |
| `__call__` | `obj()` | `obj(args)` |
| `__hash__` | `hash()` | `hash(obj)` |
| `__bool__` | `bool()`, `if` | `if obj:` |
| `__enter__` | `with obj as x:` | Context manager |
| `__exit__` | End of `with` block | Context manager |

---

## 7. Properties and Getters/Setters

### Why Properties?

In Python, we prefer **properties** over explicit getters/setters because they look clean from the outside while controlling access internally.

```python
class Temperature:
    def __init__(self, celsius=0):
        self._celsius = celsius  # Internal storage (protected)

    @property
    def celsius(self):
        """Getter — accessed as an attribute, not a method"""
        return self._celsius

    @celsius.setter
    def celsius(self, value):
        """Setter — called on assignment"""
        if value < -273.15:
            raise ValueError("Temperature below absolute zero!")
        self._celsius = value

    @property
    def fahrenheit(self):
        """Computed property — calculated on the fly"""
        return (self._celsius * 9/5) + 32

    @fahrenheit.setter
    def fahrenheit(self, value):
        """Setter for computed property — converts back to celsius"""
        self._celsius = (value - 32) * 5/9

# Usage — looks like a normal attribute, but has validation
t = Temperature(25)
print(t.celsius)      # 25 — calls getter
print(t.fahrenheit)   # 77.0 — computed on the fly
t.celsius = 30        # calls setter — validation runs
# t.celsius = -300    # ValueError!
t.fahrenheit = 212    # calls setter — converts to 100 celsius
print(t.celsius)      # 100
```

### Read-Only Properties

```python
class Circle:
    def __init__(self, radius):
        self._radius = radius

    @property
    def radius(self):
        return self._radius

    @property
    def area(self):
        import math
        return math.pi * self._radius ** 2

c = Circle(5)
print(c.area)     # 78.54
# c.area = 100    # AttributeError: can't set attribute
```

---

## 8. Inheritance in Depth

### Types of Inheritance in Python

```python
# 1. SINGLE INHERITANCE
class Parent:
    pass
class Child(Parent):
    pass

# 2. MULTIPLE INHERITANCE
class Father:
    pass
class Mother:
    pass
class Child(Father, Mother):
    pass

# 3. MULTILEVEL INHERITANCE
class GrandParent:
    pass
class Parent(GrandParent):
    pass
class Child(Parent):
    pass

# 4. HIERARCHICAL INHERITANCE
class Parent:
    pass
class Child1(Parent):
    pass
class Child2(Parent):
    pass

# 5. HYBRID INHERITANCE (Multiple + Hierarchical)
class A:
    pass
class B(A):
    pass
class C(A):
    pass
class D(B, C):
    pass
```

### Diamond Problem and MRO

```python
class A:
    def greet(self):
        return "Hello from A"

class B(A):
    def greet(self):
        return "Hello from B"

class C(A):
    def greet(self):
        return "Hello from C"

class D(B, C):
    pass  # Which greet() does D use?

d = D()
print(d.greet())  # Hello from B — determined by MRO

# Check MRO
print(D.__mro__)
# (<class 'D'>, <class 'B'>, <class 'C'>, <class 'A'>, <class 'object'>)

# Or use this
print(D.mro())
# Same output
```

### Using `super()` with Multiple Inheritance

```python
class Animal:
    def __init__(self, name):
        self.name = name
        print(f"Animal.__init__: {name}")

class Mammal(Animal):
    def __init__(self, name, fur_color):
        super().__init__(name)
        self.fur_color = fur_color
        print(f"Mammal.__init__: {fur_color}")

class Bird(Animal):
    def __init__(self, name, can_fly):
        super().__init__(name)
        self.can_fly = can_fly
        print(f"Bird.__init__: {can_fly}")

class Bat(Mammal, Bird):
    def __init__(self, name, fur_color, can_fly):
        super().__init__(name, fur_color, can_fly)
        # Python calls Mammal.__init__ first (left to right in MRO)
        # But Mammal.__init__ doesn't accept can_fly!
        # This will raise TypeError!

# BETTER APPROACH: Use cooperative multiple inheritance
class Bat2(Mammal, Bird):
    def __init__(self, name, fur_color, can_fly=True):
        super().__init__(name=name)  # Only pass what Animal accepts
        # Note: Mammal and Bird both call super().__init__(name)
        # The MRO ensures this works correctly
        print(f"Bat2 initialized: {name}, {fur_color}, flies={can_fly}")
```

---

## 9. Method Resolution Order (MRO)

MRO determines the order in which Python looks up methods in a class hierarchy.

### C3 Linearization Algorithm

Python uses the **C3 linearization** algorithm to compute MRO. The rules:
1. Child class comes before parent class
2. Left parent comes before right parent
3. If there's a conflict, Python raises an error

```python
class A:
    def greet(self):
        return "A"

class B(A):
    def greet(self):
        return "B"

class C(A):
    def greet(self):
        return "C"

class D(B, C):
    pass

# MRO: D → B → C → A → object
# Python looks for greet() in this order:
# 1. D — not found
# 2. B — found! (returns "B")

print(D().greet())  # B
print(D.__mro__)
# (D, B, C, A, object)
```

### Invalid MRO Example

```python
class X:
    pass
class Y(X):
    pass
class Z(X, Y):  # ERROR! Y already inherits from X
    pass
# TypeError: Cannot create a consistent method resolution order (MRO)
```

---

## 10. Abstract Classes and Interfaces

### Using `abc` Module

```python
from abc import ABC, abstractmethod, abstractproperty

class Database(ABC):
    """Abstract base class — interface for all databases"""

    @abstractmethod
    def connect(self, connection_string):
        pass

    @abstractmethod
    def execute(self, query):
        pass

    @abstractmethod
    def close(self):
        pass

    def __enter__(self):
        """Concrete method — shared by all subclasses"""
        return self

    def __exit__(self, *args):
        self.close()

class MySQL(Database):
    def connect(self, connection_string):
        print(f"Connecting to MySQL: {connection_string}")
        return True

    def execute(self, query):
        print(f"MySQL executing: {query}")

    def close(self):
        print("MySQL connection closed")

class PostgreSQL(Database):
    def connect(self, connection_string):
        print(f"Connecting to PostgreSQL: {connection_string}")
        return True

    def execute(self, query):
        print(f"PostgreSQL executing: {query}")

    def close(self):
        print("PostgreSQL connection closed")

# Polymorphism through abstract base class
def run_query(db: Database, query: str):
    db.connect("localhost:5432")
    db.execute(query)
    db.close()

# Works with any Database subclass
run_query(MySQL("mysql://localhost"), "SELECT * FROM users")
run_query(PostgreSQL("pg://localhost"), "SELECT * FROM users")

# mysql_db = MySQL()  # ❌ ERROR if we make __init__ abstract too
```

### Protocol Classes (Python 3.8+)

```python
from typing import Protocol

class Drawable(Protocol):
    """Structural subtyping — no inheritance required"""
    def draw(self) -> str: ...

class Circle:
    def draw(self) -> str:
        return "Drawing a circle"

class Square:
    def draw(self) -> str:
        return "Drawing a square"

# Circle and Square don't inherit from Drawable, but they satisfy the protocol
def render(shape: Drawable):
    print(shape.draw())

render(Circle())  # Works — Circle has draw()
render(Square())  # Works — Square has draw()
```

---

## 11. Dataclasses

Dataclasses reduce boilerplate for classes that primarily store data.

### Basic Dataclass

```python
from dataclasses import dataclass, field

@dataclass
class Student:
    name: str
    age: int
    grade: float
    courses: list = field(default_factory=list)

    # Auto-generated: __init__, __repr__, __eq__

    def is_passing(self):
        return self.grade >= 60

s1 = Student("Alice", 20, 85.5, ["Math", "CS"])
s2 = Student("Bob", 21, 72.0)

print(s1)           # Student(name='Alice', age=20, grade=85.5, courses=['Math', 'CS'])
print(s1 == s2)     # False (compares name, age, grade, courses)
print(s1.is_passing())  # True
```

### Advanced Dataclass Features

```python
from dataclasses import dataclass, field
from typing import List

@dataclass
class Employee:
    name: str
    salary: float
    department: str = "Engineering"  # Default value

    # Custom __post_init__ — runs after __init__
    def __post_init__(self):
        if self.salary < 0:
            raise ValueError("Salary cannot be negative!")
        self.name = self.name.strip().title()  # Clean up name

    # You can add custom methods
    def raise_salary(self, percentage):
        self.salary *= (1 + percentage / 100)

@dataclass(order=True)  # Enables comparison operators
class Product:
    name: str
    price: float

    # Auto-generates __lt__, __le__, __gt__, __ge__
    # Comparison is based on the order of fields

p1 = Product("Laptop", 999.99)
p2 = Product("Phone", 699.99)
print(p1 > p2)  # True (999.99 > 699.99)

@dataclass(frozen=True)  # Immutable — cannot modify after creation
class Point:
    x: float
    y: float

p = Point(3, 4)
# p.x = 5  # ❌ FrozenInstanceError — cannot modify

# Dataclass with inheritance
@dataclass
class Person:
    name: str
    age: int

@dataclass
class Employee(Person):  # Inherits from Person
    salary: float
    department: str

emp = Employee("Alice", 30, 80000, "Engineering")
print(emp)  # Employee(name='Alice', age=30, salary=80000, department='Engineering')
```

### Dataclass vs Regular Class

```python
# Regular class — verbose
class PointRegular:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __repr__(self):
        return f"PointRegular(x={self.x}, y={self.y})"

    def __eq__(self, other):
        return self.x == other.x and self.y == other.y

    def __hash__(self):
        return hash((self.x, self.y))

# Dataclass — concise (same functionality)
@dataclass(frozen=True)
class PointDataclass:
    x: float
    y: float
```

---

## 12. Slots

`__slots__` restricts the attributes an object can have and saves memory.

```python
class WithoutSlots:
    def __init__(self, x, y):
        self.x = x
        self.y = y

class WithSlots:
    __slots__ = ('x', 'y')  # Only these attributes allowed

    def __init__(self, x, y):
        self.x = x
        self.y = y

# WithoutSlots uses a __dict__ — more memory
obj1 = WithoutSlots(1, 2)
print(obj1.__dict__)  # {'x': 1, 'y': 2} — dict overhead

# WithSlots uses less memory — no __dict__
obj2 = WithSlots(1, 2)
# print(obj2.__dict__)  # ❌ AttributeError — no __dict__
print(obj2.x)  # 1

# Prevents adding new attributes
obj2.z = 3  # ❌ AttributeError: 'WithSlots' object has no attribute 'z'

# Memory comparison
import sys
print(sys.getsizeof(obj1.__dict__))  # ~200 bytes (dict overhead)
# WithSlots has no __dict__ at all — saves ~200 bytes per instance

# For 1 million objects, that's ~200MB saved!
```

### When to Use Slots

| Scenario | Use `__slots__`? |
|----------|-------------------|
| Creating millions of small objects | ✅ Yes — saves memory |
| Need dynamic attributes | ❌ No — slots prevent this |
| Inheritance with non-slot parent | ⚠️ Complicated — `__slots__` doesn't work well with complex inheritance |
| Prototyping / small scripts | ❌ No — premature optimization |

---

## 13. Composition vs Aggregation

### Composition ("has-a" — strong relationship)

The child cannot exist without the parent. If parent dies, child dies too.

```python
class Engine:
    def __init__(self, horsepower):
        self.horsepower = horsepower
        self.running = False

    def start(self):
        self.running = True
        return f"Engine started ({self.horsepower} HP)"

    def stop(self):
        self.running = False
        return "Engine stopped"

class Car:
    def __init__(self, make, model, horsepower):
        self.make = make
        self.model = model
        self.engine = Engine(horsepower)  # Car HAS an Engine — composition

    def start(self):
        return f"{self.make} {self.model}: {self.engine.start()}"

    def stop(self):
        return f"{self.make} {self.model}: {self.engine.stop()}"

# Engine is created inside Car — if Car is destroyed, Engine is too
car = Car("Toyota", "Camry", 203)
print(car.start())  # Toyota Camry: Engine started (203 HP)
```

### Aggregation ("has-a" — weak relationship)

The child can exist independently of the parent.

```python
class Professor:
    def __init__(self, name, department):
        self.name = name
        self.department = department

class University:
    def __init__(self, name):
        self.name = name
        self.professors = []  # Aggregation — professors exist independently

    def add_professor(self, professor):
        self.professors.append(professor)

# Professors can exist without the university
prof = Dr. Smith, "CS"
uni = University("MIT")
uni.add_professor(prof)
# If university closes, professors still exist
```

---

## 14. Design Patterns in Python

### Singleton Pattern

```python
class Singleton:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

# Both create the same object
s1 = Singleton()
s2 = Singleton()
print(s1 is s2)  # True
```

### Factory Pattern

```python
from abc import ABC, abstractmethod

class Animal(ABC):
    @abstractmethod
    def speak(self):
        pass

class Dog(Animal):
    def speak(self):
        return "Woof!"

class Cat(Animal):
    def speak(self):
        return "Meow!"

class AnimalFactory:
    @staticmethod
    def create_animal(animal_type):
        if animal_type == "dog":
            return Dog()
        elif animal_type == "cat":
            return Cat()
        raise ValueError(f"Unknown animal type: {animal_type}")

# Client code doesn't need to know about Dog/Cat classes
dog = AnimalFactory.create_animal("dog")
print(dog.speak())  # Woof!
```

### Observer Pattern

```python
class EventEmitter:
    def __init__(self):
        self._listeners = {}

    def on(self, event, callback):
        if event not in self._listeners:
            self._listeners[event] = []
        self._listeners[event].append(callback)

    def emit(self, event, *args, **kwargs):
        for callback in self._listeners.get(event, []):
            callback(*args, **kwargs)

# Usage
emitter = EventEmitter()

def on_user_created(user):
    print(f"Welcome email sent to {user}")

def on_user_created_log(user):
    print(f"User created: {user}")

emitter.on("user_created", on_user_created)
emitter.on("user_created", on_user_created_log)

emitter.emit("user_created", "Alice")
# Welcome email sent to Alice
# User created: Alice
```

### Strategy Pattern

```python
class SortStrategy:
    def sort(self, data):
        raise NotImplementedError

class BubbleSort(SortStrategy):
    def sort(self, data):
        print("Sorting using Bubble Sort")
        return sorted(data)

class QuickSort(SortStrategy):
    def sort(self, data):
        print("Sorting using Quick Sort")
        return sorted(data)

class Sorter:
    def __init__(self, strategy: SortStrategy):
        self.strategy = strategy

    def sort(self, data):
        return self.strategy.sort(data)

# Change strategy at runtime
sorter = Sorter(BubbleSort())
print(sorter.sort([3, 1, 2]))  # [1, 2, 3]

sorter.strategy = QuickSort()  # Switch strategy
print(sorter.sort([3, 1, 2]))  # [1, 2, 3]
```

---

## 15. Encapsulation Details

### Python's Naming Conventions

```python
class Example:
    def __init__(self):
        self.public = "anyone can access"       # No underscore
        self._protected = "internal use"        # Single underscore
        self.__private = "name mangled"         # Double underscore
        self.__very_private__ = "special dunders" # Double leading AND trailing

    def public_method(self):
        """Anyone can call this"""
        pass

    def _protected_method(self):
        """Convention: internal use"""
        pass

    def __private_method(self):
        """Name mangled to _Example__private_method"""
        pass

e = Example()

# All accessible — Python has no true access control
print(e.public)             # ✅
print(e._protected)         # ✅ (but convention says don't)
# print(e.__private)        # ❌ AttributeError
print(e._Example__private)  # ✅ (name mangling)
```

### Why Encapsulation Matters in Python

```python
class BankAccount:
    def __init__(self, balance):
        self.__balance = balance  # Protected — forces use of methods

    @property
    def balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be positive")
        self.__balance += amount
        self.__log_transaction("DEPOSIT", amount)

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal must be positive")
        if amount > self.__balance:
            raise ValueError("Insufficient funds")
        self.__balance -= amount
        self.__log_transaction("WITHDRAWAL", amount)

    def __log_transaction(self, type, amount):
        """Private — only accessible within the class"""
        print(f"[LOG] {type}: ${amount:.2f} | Balance: ${self.__balance:.2f}")

account = BankAccount(1000)
account.deposit(500)    # [LOG] DEPOSIT: $500.00 | Balance: $1500.00
account.withdraw(200)   # [LOG] WITHDRAWAL: $200.00 | Balance: $1300.00
print(account.balance)  # 1300

# Can't directly manipulate balance
# account.__balance = 1000000  # Creates a new attribute, doesn't modify the real one!
# print(account.__balance)     # 1000000 — but account.balance is still 1300!
```

---

## 16. Interview Q&A

### Q1: What is the difference between `==` and `is`?

```python
class A:
    pass

a = A()
b = A()
c = a

print(a == b)   # False — different objects
print(a == c)    # True  — same object
print(a is b)   # False — different objects (different memory addresses)
print(a is c)    # True  — same object (same memory address)

# is checks identity (memory address), == checks equality (value)
# For small integers (-5 to 256), Python caches them:
x = 256
y = 256
print(x is y)    # True — Python caches small integers

x = 257
y = 257
print(x is y)    # False (in interactive mode) — not cached
```

### Q2: What is the difference between `__str__` and `__repr__`?

| Method | Purpose | Who Uses It | Should Return |
|--------|---------|-------------|---------------|
| `__str__` | Human-readable | `print()`, `str()`, f-strings | Readable string |
| `__repr__` | Developer-readable | REPL, `repr()`, debugging | Unambiguous string |

```python
class Date:
    def __init__(self, year, month, day):
        self.year = year
        self.month = month
        self.day = day

    def __str__(self):
        return f"{self.day}/{self.month}/{self.year}"  # For users

    def __repr__(self):
        return f"Date({self.year}, {self.month}, {self.day})"  # For developers

d = Date(2024, 3, 15)
print(d)       # 15/3/2024 — __str__
print(repr(d)) # Date(2024, 3, 15) — __repr__
```

### Q3: What is the Diamond Problem?

When a class inherits from two classes that both inherit from the same base class:

```python
class A:
    def greet(self):
        return "Hello from A"

class B(A):
    def greet(self):
        return "Hello from B"

class C(A):
    def greet(self):
        return "Hello from C"

class D(B, C):
    pass

# Python resolves it using C3 linearization (MRO):
# D → B → C → A → object
print(D().greet())  # Hello from B (B comes first in MRO)
print(D.__mro__)
```

### Q4: What is Duck Typing?

```python
# "If it walks like a duck and quacks like a duck, it's a duck"
class Duck:
    def walk(self):
        return "Waddle"
    def quack(self):
        return "Quack"

class Person:
    def walk(self):
        return "Stride"
    def quack(self):
        return "I'm imitating a duck"

def observe(thing):
    print(thing.walk())   # Python doesn't check type
    print(thing.quack())  # Just checks if methods exist

observe(Duck())    # Works
observe(Person())  # Also works — no common parent class needed
```

### Q5: What is the difference between a Class Variable and an Instance Variable?

```python
class Dog:
    species = "Canis familiaris"  # Class variable — shared

    def __init__(self, name):
        self.name = name  # Instance variable — unique

dog1 = Dog("Buddy")
dog2 = Dog("Max")

print(dog1.species)   # Canis familiaris (class variable)
print(dog1.name)      # Buddy (instance variable)
print(dog2.species)   # Canis familiaris (same class variable)
print(dog2.name)      # Max (different instance variable)

# Modifying class variable affects ALL instances
Dog.species = "Canis lupus"
print(dog1.species)   # Canis lupus
print(dog2.species)   # Canis lupus

# But creating an instance variable with same name shadows it
dog1.species = "Custom"
print(dog1.species)   # Custom (instance variable)
print(dog2.species)   # Canis lupus (still class variable)
print(Dog.species)    # Canis lupus (unchanged)
```

### Q6: What is Method Resolution Order (MRO)?

```python
class A:
    def greet(self):
        return "A"

class B(A):
    def greet(self):
        return "B"

class C(A):
    def greet(self):
        return "C"

class D(B, C):
    pass

# MRO: D → B → C → A → object
print(D.__mro__)
# Python uses C3 linearization algorithm
# When you call d.greet(), Python looks in order:
# 1. D — not found
# 2. B — found! Returns "B"
```

### Q7: What are Abstract Classes and When to Use Them?

```python
from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

    @abstractmethod
    def perimeter(self):
        pass

    def describe(self):  # Concrete method
        return f"Area: {self.area()}"

# Use abstract classes when:
# 1. You want to define an interface that ALL subclasses must implement
# 2. You want to prevent instantiation of a base class
# 3. You want to enforce a contract
```

### Q8: What is `__slots__` and Why Use It?

```python
class WithoutSlots:
    def __init__(self, x):
        self.x = x

class WithSlots:
    __slots__ = ('x',)
    def __init__(self, x):
        self.x = x

# Benefits:
# 1. Memory savings — no __dict__ overhead
# 2. Faster attribute access
# 3. Prevents accidental attribute creation

# When to use:
# - Creating many instances (millions)
# - Memory-constrained environments
# - When you know all attributes upfront
```

### Q9: Explain the `super()` Function

```python
class Parent:
    def __init__(self):
        print("Parent.__init__")

class Child(Parent):
    def __init__(self):
        super().__init__()  # Calls Parent.__init__()
        print("Child.__init__")

Child()
# Output:
# Parent.__init__
# Child.__init__

# In multiple inheritance:
class A:
    def __init__(self):
        print("A")
class B(A):
    def __init__(self):
        super().__init__()
        print("B")
class C(A):
    def __init__(self):
        super().__init__()
        print("C")
class D(B, C):
    def __init__(self):
        super().__init__()
        print("D")

D()
# Output: A, C, B, D — follows MRO (D → B → C → A)
```

### Q10: What is the Difference Between Composition and Inheritance?

| Aspect | Inheritance | Composition |
|--------|------------|-------------|
| Relationship | "is-a" | "has-a" |
| Coupling | Tight | Loose |
| Reuse | Code reuse | Behavior reuse |
| Example | Dog is an Animal | Car has an Engine |
| Flexibility | Less flexible | More flexible |

```python
# Inheritance — "is-a"
class Dog(Animal):  # Dog IS an Animal
    pass

# Composition — "has-a"
class Car:
    def __init__(self):
        self.engine = Engine()  # Car HAS an Engine
```

### Q11: What are Decorators in Python?

```python
# A decorator is a function that modifies another function
def my_decorator(func):
    def wrapper(*args, **kwargs):
        print("Before function call")
        result = func(*args, **kwargs)
        print("After function call")
        return result
    return wrapper

@my_decorator
def say_hello(name):
    print(f"Hello, {name}!")
    return f"greeted {name}"

say_hello("Alice")
# Before function call
# Hello, Alice!
# After function call

# Equivalent to:
# say_hello = my_decorator(say_hello)
```

### Q12: What is the difference between a Class Method and a Static Method?

```python
class MyClass:
    class_var = "I'm a class variable"

    @classmethod
    def class_method(cls):
        """Access to cls (the class)"""
        return f"Class method: {cls.__class__}, class_var: {cls.class_var}"

    @staticmethod
    def static_method():
        """No access to self or cls"""
        return "Static method: just a utility function"

# Class method:
# - Has access to cls (the class itself)
# - Can modify class state
# - Used as factory methods
# - Called on class or instance

# Static method:
# - No access to self or cls
# - Just a regular function inside a class
# - Used for utility functions
# - Called on class or instance
```

### Q13: How does Python Handle Memory Management?

```python
# Python uses reference counting + garbage collector
import sys

class MyClass:
    def __del__(self):
        print("Object destroyed")

a = MyClass()
print(sys.getrefcount(a))  # 2 (a + getrefcount's temporary reference)

b = a  # Another reference
print(sys.getrefcount(a))  # 3

del b  # Remove one reference
print(sys.getrefcount(a))  # 2

del a  # Remove last reference — object is destroyed
# Object destroyed
```

### Q14: What is the GIL and How Does It Affect OOP?

```python
# GIL (Global Interpreter Lock) — only one thread executes Python at a time
# This means:
# - Thread safety is built-in for simple operations
# - But CPU-bound multi-threading doesn't help
# - Use multiprocessing for CPU-bound tasks

# OOP implication:
# - Instance methods are thread-safe by default (GIL)
# - But shared mutable state still needs locks
```

### Q15: What are Property Decorators and Why Use Them?

```python
class Circle:
    def __init__(self, radius):
        self._radius = radius  # Convention: "internal"

    @property
    def radius(self):
        """Getter — accessed as an attribute"""
        return self._radius

    @radius.setter
    def radius(self, value):
        """Setter — called on assignment"""
        if value < 0:
            raise ValueError("Radius cannot be negative")
        self._radius = value

    @property
    def area(self):
        """Read-only computed property"""
        return 3.14159 * self._radius ** 2

c = Circle(5)
print(c.radius)    # 5 — calls getter
c.radius = 10      # calls setter — validation runs
print(c.area)      # 314.159 — computed on the fly
# c.area = 50      # AttributeError — no setter for read-only property
```

---

## Summary: What to Say in an Interview

**"Can you explain OOPs?"**

> "OOPs is a programming paradigm based on four pillars:
> 1. **Encapsulation** — bundling data and methods, restricting access (using `_` and `__` prefixes)
> 2. **Abstraction** — hiding complex details, showing only essentials (using abstract classes)
> 3. **Inheritance** — creating new classes from existing ones, promoting code reuse
> 4. **Polymorphism** — same interface, different implementations (method overriding, operator overloading)
>
> In Python specifically, we have duck typing instead of strict interfaces, properties instead of explicit getters/setters, and magic methods for operator overloading."

**"What makes Python OOP different from Java/C++?"**

> "Python is more flexible:
> - No access modifiers — just conventions (`_` for protected, `__` for name mangling)
> - Duck typing — objects are defined by behavior, not inheritance
> - Multiple inheritance with MRO (C3 linearization)
> - Everything is an object (even functions, classes, modules)
> - Magic methods for rich object behavior
> - Dataclasses for concise data-holding classes
> - No interfaces — use abstract classes or protocols"

---

*This guide covers everything you need for Python OOPs interviews. Good luck!* 🚀
