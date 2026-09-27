# OOPs & Programming Languages — Complete Interview Guide

> Covers C++, Java, and Python concepts that interviewers love to ask. Every concept includes: what it is, why it matters, code examples, and common follow-up questions.

---

## Table of Contents
1. [Object-Oriented Programming Fundamentals](#1-oops-fundamentals)
2. [Classes & Objects](#2-classes--objects)
3. [Inheritance](#3-inheritance)
4. [Polymorphism](#4-polymorphism)
5. [Encapsulation](#5-encapsulation)
6. [Abstraction](#6-abstraction)
7. [Constructors & Destructors](#7-constructors--destructors)
8. [Memory Management](#8-memory-management)
9. [C++ Specific Concepts](#9-c-specific-concepts)
10. [Java Specific Concepts](#10-java-specific-concepts)
11. [Python Specific Concepts](#11-python-specific-concepts)
12. [Comparison Table: C++ vs Java vs Python](#12-comparison-table)
13. [Top 30 Interview Questions & Answers](#13-top-30-interview-questions)

---

## 1. OOPs Fundamentals

### What is OOP?
Object-Oriented Programming is a paradigm where you organize code around **objects** (data + behavior) rather than functions and logic. It models real-world entities.

### Four Pillars of OOP:
```
1. Encapsulation   → Hiding internal details, exposing only what's necessary
2. Abstraction      → Showing only essential features, hiding complexity
3. Inheritance      → Acquiring properties from a parent class
4. Polymorphism     → Same interface, different implementations
```

### Why OOP matters:
- **Code reusability** — write once, use many times (inheritance)
- **Maintainability** — changes in one place don't break everything
- **Modularity** — code is organized into logical units
- **Scalability** — large systems are easier to manage

### OOP vs Procedural Programming:
```
Procedural:                    OOP:
├── Functions                  ├── Classes
├── Global data                ├── Objects (encapsulated data)
├── Sequential execution       ├── Methods (behavior)
├── Hard to scale              ├── Easy to scale
└── Example: C                 └── Example: Java, C++
```

---

## 2. Classes & Objects

### Class
A **blueprint** or template that defines properties (attributes) and behaviors (methods) of a type.

### Object
An **instance** of a class. Created at runtime from the blueprint.

```cpp
// C++ Example
class Car {
private:
    string brand;
    int speed;
    
public:
    // Constructor
    Car(string b, int s) : brand(b), speed(s) {}
    
    // Method
    void accelerate() { speed += 10; }
    string getBrand() { return brand; }
};

// Creating objects
Car car1("Toyota", 100);  // object on stack
Car* car2 = new Car("Honda", 120);  // object on heap
```

```java
// Java Example
class Car {
    private String brand;
    private int speed;
    
    // Constructor
    Car(String brand, int speed) {
        this.brand = brand;
        this.speed = speed;
    }
    
    void accelerate() { speed += 10; }
    String getBrand() { return brand; }
}

// Creating objects (all objects are on heap in Java)
Car car1 = new Car("Toyota", 100);
```

```python
# Python Example
class Car:
    def __init__(self, brand, speed):  # constructor
        self.brand = brand  # instance variable
        self.speed = speed
    
    def accelerate(self):
        self.speed += 10

car1 = Car("Toyota", 100)  # object
car1.accelerate()           # method call
print(car1.speed)           # 110
```

### Instance vs Class Variables:
```cpp
class Student {
    string name;           // instance variable (unique per object)
    static int count;      // class variable (shared across all objects)
};

int Student::count = 0;   // initialize static variable
```

### Key Differences:
| Concept | C++ | Java | Python |
|---------|-----|------|--------|
| Class definition | `class Car {}` | `class Car {}` | `class Car:` |
| Object creation | `Car c("Toyota");` or `new Car()` | `new Car()` | `Car()` |
| Access modifier | `public/private/protected` | `public/private/protected` | `_` convention (no enforcement) |
| this pointer | Explicit `this->` | Implicit `this.` | Explicit `self.` |

---

## 3. Inheritance

### What is Inheritance?
A mechanism where a **child class** (derived/subclass) acquires properties and methods of a **parent class** (base/superclass).

### Why use it?
- Code reuse — don't rewrite what already exists
- Polymorphism — treat different objects uniformly
- Logical hierarchy — model real-world relationships (Animal → Dog, Cat)

### Types of Inheritance:

#### Single Inheritance
```cpp
class Animal {
public:
    void eat() { cout << "Eating..."; }
};

class Dog : public Animal {
public:
    void bark() { cout << "Barking..."; }
};

Dog d;
d.eat();   // inherited from Animal
d.bark();  // Dog's own method
```

#### Multiple Inheritance (C++ only)
```cpp
class Engine {
public:
    void start() { cout << "Engine started"; }
};

class Wheels {
public:
    void roll() { cout << "Wheels rolling"; }
};

class Car : public Engine, public Wheels {
    // Car inherits from both Engine and Wheels
};

Car c;
c.start();  // from Engine
c.roll();   // from Wheels
```

#### Why Java doesn't support multiple inheritance:
**The Diamond Problem:**
```cpp
class A {
public:
    void show() { cout << "A"; }
};

class B : public A {
public:
    void show() { cout << "B"; }
};

class C : public A {
public:
    void show() { cout << "C"; }
};

class D : public B, public C {
    // D.show() — ambiguous! Which show() to call?
    // B::show() or C::show()?
};
```

Java avoids this by not allowing multiple class inheritance. But it allows multiple **interface** inheritance.

#### Hierarchical Inheritance
```
        Animal
       /      \
     Dog      Cat
```

#### Multilevel Inheritance
```
Animal → Mammal → Dog
```

### Access Specifiers in Inheritance:
```
Member    |  public   |  protected  |  private
--------- | --------- | ----------- | ---------
Same class|    ✅     |     ✅      |    ✅
Child     |    ✅     |     ✅      |    ❌
Outside   |    ✅     |     ❌      |    ❌
```

### `super` / `parent` keyword:
```python
class Animal:
    def __init__(self, name):
        self.name = name

class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name)  # call parent constructor
        self.breed = breed
```

```java
class Animal {
    Animal(String name) { this.name = name; }
}

class Dog extends Animal {
    Dog(String name, String breed) {
        super(name);  // call parent constructor (must be first line)
        this.breed = breed;
    }
}
```

### Interview Follow-ups:
- **Q: Can constructor be inherited?**
  No. Constructors are not inherited. Child must define its own or call parent's via `super()`.
  
- **Q: What is the `final` keyword in inheritance?**
  `final class` → can't be extended. `final method` → can't be overridden. `final variable` → can't be reassigned.

---

## 4. Polymorphism

### What is Polymorphism?
**"Same interface, different implementations."** The word means "many forms."

### Two Types:

#### 1. Compile-Time Polymorphism (Static/Method Overloading)
Same method name, different parameters. Resolved at compile time.

```cpp
class Calculator {
public:
    int add(int a, int b) { return a + b; }
    double add(double a, double b) { return a + b; }
    int add(int a, int b, int c) { return a + b + c; }
};

Calculator calc;
calc.add(2, 3);        // calls int version
calc.add(2.5, 3.5);    // calls double version
calc.add(1, 2, 3);     // calls 3-param version
```

```java
class Calculator {
    int add(int a, int b) { return a + b; }
    double add(double a, double b) { return a + b; }
}

// Same in Java — resolved at compile time based on parameter types
```

```python
class Calculator:
    def add(self, a, b=None, c=None):
        if b is not None and c is not None:
            return a + b + c
        elif b is not None:
            return a + b
        # Python doesn't have true overloading — uses default params
```

#### 2. Runtime Polymorphism (Dynamic/Method Overriding)
Parent and child have same method signature. Which one runs is decided at **runtime**. This is the real power of polymorphism.

```cpp
class Animal {
public:
    virtual void speak() { cout << "..."; }  // virtual is key!
};

class Dog : public Animal {
public:
    void speak() override { cout << "Woof!"; }
};

class Cat : public Animal {
public:
    void speak() override { cout << "Meow!"; }
};

// Runtime polymorphism
Animal* animals[3];
animals[0] = new Animal();
animals[1] = new Dog();
animals[2] = new Cat();

for (int i = 0; i < 3; i++) {
    animals[i]->speak();  // calls the RIGHT version at runtime
}
// Output: ... Woof! Meow!
```

```java
class Animal {
    void speak() { System.out.println("..."); }
}

class Dog extends Animal {
    @Override
    void speak() { System.out.println("Woof!"); }
}

class Cat extends Animal {
    @Override
    void speak() { System.out.println("Meow!"); }
}

// Same behavior — no virtual keyword needed in Java (all non-static methods are virtual)
```

```python
class Animal:
    def speak(self):
        print("...")

class Dog(Animal):
    def speak(self):  # overriding
        print("Woof!")

class Cat(Animal):
    def speak(self):  # overriding
        print("Meow!")

# Python is dynamically typed — polymorphism works naturally
animals = [Animal(), Dog(), Cat()]
for a in animals:
    a.speak()  # ... Woof! Meow!
```

### Virtual Functions & Vtable (C++ Specific):

**What is a virtual function?**
A function declared with `virtual` in the base class that can be overridden in derived classes. The correct version is called at runtime.

**How does it work internally? (vtable)**
```
When a class has virtual functions, the compiler creates a vtable (virtual table):
- A vtable is an array of function pointers
- Each class with virtual functions has its own vtable
- Each object contains a vptr (virtual pointer) that points to its class's vtable

Memory layout of Dog object:
┌──────────────┐
│ vptr ────────┼──→ Dog's vtable ──→ Dog::speak()
│ data members │
└──────────────┘

When you call obj->speak():
1. Follow vptr to the vtable
2. Look up the function pointer at the correct index
3. Call the function it points to
```

**Why is `virtual` keyword needed in C++?**
Without `virtual`, C++ uses **static binding** — the function call is resolved at compile time based on the pointer type, not the actual object type.

```cpp
class Base {
public:
    void show() { cout << "Base"; }
};

class Derived : public Base {
public:
    void show() { cout << "Derived"; }
};

Base* ptr = new Derived();
ptr->show();  // Output: "Base" (NOT "Derived"!) — no virtual!
```

```cpp
class Base {
public:
    virtual void show() { cout << "Base"; }  // now virtual
};

class Derived : public Base {
public:
    void show() override { cout << "Derived"; }
};

Base* ptr = new Derived();
ptr->show();  // Output: "Derived" ✅ — runtime polymorphism works
```

### Pure Virtual Functions & Abstract Classes:
```cpp
class Shape {
public:
    virtual double area() = 0;  // pure virtual function (= 0)
    virtual ~Shape() {}          // always virtual destructor
};

// Shape is now an Abstract Class — can't create objects of it
// class s;  // ❌ ERROR

class Circle : public Shape {
    double radius;
public:
    Circle(double r) : radius(r) {}
    double area() override { return 3.14159 * radius * radius; }
};
```

### Method Overriding vs Overloading:
| Feature | Overloading | Overriding |
|---------|------------|------------|
| Same class? | Yes (or inherited) | Parent-child relationship |
| Parameters | Must differ | Must be same |
| Return type | Can differ | Must be same (or covariant) |
| Binding | Compile-time | Runtime |
| Keyword | None | `override` (C++/Java), `@Override` (Java) |

---

## 5. Encapsulation

### What is Encapsulation?
**Bundling data (attributes) and methods (behaviors) into a single unit (class), and restricting direct access to some components.**

It's about **data hiding** — controlling what's accessible from outside.

### How it works:
```cpp
class BankAccount {
private:
    double balance;  // can't be accessed directly from outside
    
public:
    BankAccount(double initial) : balance(initial) {}
    
    // Controlled access through methods
    void deposit(double amount) {
        if (amount > 0) balance += amount;  // validation!
    }
    
    void withdraw(double amount) {
        if (amount > 0 && amount <= balance) balance -= amount;  // validation!
    }
    
    double getBalance() { return balance; }  // read-only access
};

BankAccount acc(1000);
// acc.balance = -500;  // ❌ Can't access private member
acc.deposit(500);       // ✅ Controlled access with validation
```

### Why Encapsulation Matters:
1. **Data protection** — prevent invalid states (negative balance, etc.)
2. **Internal changes don't break external code** — you can change how `deposit()` works without affecting code that calls it
3. **Debugging** — all access goes through methods, easy to add logging
4. **Flexibility** — can add validation, caching, or locking later

### Getters and Setters:
```java
class Person {
    private String name;
    private int age;
    
    // Getter
    public String getName() { return name; }
    
    // Setter with validation
    public void setAge(int age) {
        if (age >= 0 && age <= 150) {
            this.age = age;
        } else {
            throw new IllegalArgumentException("Invalid age");
        }
    }
}
```

### Python's Approach (Convention-based):
Python doesn't have `private`/`public` keywords. It uses naming conventions:
```python
class Person:
    def __init__(self, name, age):
        self.name = name       # public
        self._age = age        # protected (convention only)
        self.__secret = "xyz"  # name-mangled (pseudo-private)
    
p = Person("Karan", 22)
print(p.name)       # ✅ works
print(p._age)       # ⚠️ works but shouldn't be accessed
# print(p.__secret)  # ❌ AttributeError
print(p._Person__secret)  # ✅ technically accessible (name mangling)
```

---

## 6. Abstraction

### What is Abstraction?
**Hiding complex implementation details and showing only the essential features to the user.**

### Abstraction vs Encapsulation:
```
Encapsulation: Hiding DATA (variables) + providing controlled access
Abstraction:   Hiding IMPLEMENTATION COMPLEXITY + showing only interface

Example:
- Abstraction: You use `.sort()` without knowing which sorting algorithm it uses
- Encapsulation: The sorting algorithm's internal variables are private
```

### Achieving Abstraction:

#### 1. Abstract Classes (can have both abstract and concrete methods)
```cpp
class Database {
public:
    virtual void connect() = 0;      // pure virtual — abstract
    virtual void query(string sql) = 0;  // pure virtual
    
    void logConnection() {            // concrete method
        cout << "Connected to database";
    }
};

class MySQL : public Database {
public:
    void connect() override {
        // MySQL-specific connection logic
    }
    void query(string sql) override {
        // MySQL-specific query logic
    }
};
```

#### 2. Interfaces (pure abstraction)

**C++:** Uses pure abstract classes (no data members, all methods pure virtual)
```cpp
class ILogger {
public:
    virtual void log(string message) = 0;
    virtual ~ILogger() {}
};

class FileLogger : public ILogger {
public:
    void log(string message) override {
        // write to file
    }
};

class ConsoleLogger : public ILogger {
public:
    void log(string message) override {
        cout << message;
    }
};

// Code that uses ILogger doesn't care which implementation
void process(ILogger& logger) {
    logger.log("Processing...");
}
```

**Java:** Has explicit `interface` keyword
```java
interface Drawable {
    void draw();  // implicitly public and abstract
}

class Circle implements Drawable {
    @Override
    public void draw() {
        System.out.println("Drawing circle");
    }
}

class Rectangle implements Drawable {
    @Override
    public void draw() {
        System.out.println("Drawing rectangle");
    }
}

// Java supports multiple interface inheritance
class Widget implements Drawable, Clickable, Scrollable {
    // must implement all methods from all interfaces
}
```

**Python:** Uses ABC (Abstract Base Class) module
```python
from abc import ABC, abstractmethod

class Database(ABC):
    @abstractmethod
    def connect(self):
        pass  # no implementation
    
    def log(self):  # concrete method
        print("Connected")

class MySQL(Database):
    def connect(self):  # must implement
        print("MySQL connected")

# db = Database()  # ❌ Can't instantiate abstract class
db = MySQL()       # ✅
db.connect()       # MySQL connected
db.log()           # Connected
```

---

## 7. Constructors & Destructors

### Constructor
A special method called **automatically when an object is created**. Used to initialize the object.

### Destructor
A special method called **automatically when an object is destroyed**. Used for cleanup (freeing memory, closing files, etc.).

### Types of Constructors:

#### Default Constructor
```cpp
class Student {
    string name;
    int age;
public:
    Student() {  // default constructor (no params)
        name = "Unknown";
        age = 0;
    }
};

Student s;  // calls Student()
```

#### Parameterized Constructor
```cpp
class Student {
    string name;
    int age;
public:
    Student(string n, int a) : name(n), age(a) {}  // initializer list
    
    // Alternative: assignment in body
    // Student(string n, int a) {
    //     name = n;
    //     age = a;
    // }
};

Student s("Karan", 22);
```

#### Copy Constructor
```cpp
class Student {
    string name;
    int* grades;
public:
    Student(string n, int g) : name(n) {
        grades = new int(g);
    }
    
    // Copy constructor
    Student(const Student& other) : name(other.name) {
        grades = new int(*other.grades);  // DEEP COPY
    }
    
    ~Student() { delete grades; }  // destructor
};

Student s1("Karan", 95);
Student s2 = s1;  // calls copy constructor — deep copy
```

### Shallow Copy vs Deep Copy:

```cpp
// SHALLOW COPY (default behavior)
class Shallow {
    int* data;
public:
    Shallow(int val) { data = new int(val); }
    // Compiler-generated copy constructor just copies the pointer
    // Both objects point to SAME memory → double free error!
};

// DEEP COPY (explicit copy constructor)
class Deep {
    int* data;
public:
    Deep(int val) { data = new int(val); }
    Deep(const Deep& other) {
        data = new int(*other.data);  // allocate new memory, copy value
    }
    ~Deep() { delete data; }
};
```

```
Shallow Copy:                    Deep Copy:
┌──────────┐                    ┌──────────┐
│ obj1     │                    │ obj1     │
│ ptr ─────┼──→ [100] ←────┐   │ ptr ─────┼──→ [100]
└──────────┘               │   └──────────┘
┌──────────┐               │   ┌──────────┐
│ obj2     │               │   │ obj2     │
│ ptr ─────┼───────────────┘   │ ptr ─────┼──→ [100] (different memory!)
└──────────┘                   └──────────┘
    DANGEROUS!                      SAFE
```

### Constructor Initialization List:
```cpp
class Student {
    const int id;       // must be initialized, can't assign later
    string& nickname;   // references must be initialized
public:
    // Initialization list (ONLY way to initialize const/reference members)
    Student(int i, string& n) : id(i), nickname(n) {}
    
    // This WON'T work:
    // Student(int i, string& n) {
    //     id = i;        // ❌ ERROR: can't assign to const
    //     nickname = n;  // ❌ ERROR: can't assign to reference
    // }
};
```

### Destructor Rules:
```cpp
class Resource {
public:
    Resource() { cout << "Acquired"; }
    ~Resource() { cout << "Released"; }  // cleanup
};

// Destructor called automatically when object goes out of scope
{
    Resource r;          // "Acquired"
}                       // "Released" — destructor called

// With pointers, YOU must delete
Resource* r = new Resource();  // "Acquired"
delete r;                      // "Released" — manual cleanup needed
// If you forget delete → memory leak!
```

### Virtual Destructors (Critical in C++):
```cpp
class Base {
public:
    Base() { cout << "Base created"; }
    ~Base() { cout << "Base destroyed"; }  // NOT virtual!
};

class Derived : public Base {
    int* data;
public:
    Derived() { data = new int[1000]; }
    ~Derived() { delete[] data; cout << "Derived destroyed"; }
};

Base* ptr = new Derived();
delete ptr;
// Output: "Base destroyed"
// ⚠️ Derived's destructor NEVER called → MEMORY LEAK!

// Fix: make destructor virtual
class Base {
public:
    virtual ~Base() { cout << "Base destroyed"; }  // ✅ now virtual
};

// Now: "Base destroyed" then "Derived destroyed" ✅
```

### Rule: If a class has virtual functions, always make the destructor virtual.

---

## 8. Memory Management

### Stack vs Heap:

```
STACK                              HEAP
├── Fast (just moves pointer)      ├── Slow (OS allocates)
├── Automatic cleanup              ├── Manual cleanup (C++) / GC (Java/Python)
├── Limited size (usually 1-8 MB)  ├── Large (GBs available)
├── Stores local variables         ├── Stores dynamic objects
├── LIFO order                     ├── No particular order
└── Memory fragmentation: None     └── Can fragment over time
```

### C++ Memory Management:

```cpp
// Stack allocation
int x = 10;                    // on stack
int arr[100];                  // on stack
Student s("Karan", 22);       // on stack

// Heap allocation
int* p = new int(10);          // on heap
int* arr = new int[100];       // on heap
Student* s = new Student("Karan", 22);  // on heap

// Cleanup
delete p;        // free single object
delete[] arr;    // free array
delete s;        // free object

// Memory leak if you forget to delete!
```

### Smart Pointers (C++11+):
Automatic memory management — no need to call `delete`.

```cpp
#include <memory>

// Unique pointer — single owner, auto-deleted
unique_ptr<int> p1 = make_unique<int>(10);
unique_ptr<int> p2 = std::move(p1);  // transfer ownership
// p1 is now null, p2 owns the memory

// Shared pointer — multiple owners, reference counted
shared_ptr<int> p3 = make_shared<int>(20);
shared_ptr<int> p4 = p3;  // both point to same memory
// Memory freed when last shared_ptr is destroyed

// Weak pointer — non-owning reference (breaks circular references)
weak_ptr<int> wp = p3;  // doesn't increase ref count
if (auto sp = wp.lock()) {
    // sp is a shared_ptr, memory is alive
}
```

### Why smart pointers?
```cpp
// ❌ BAD: manual memory management
void process() {
    Student* s = new Student("Karan", 22);
    // if exception thrown here → memory leak!
    s->doSomething();
    delete s;  // might be skipped
}

// ✅ GOOD: smart pointer
void process() {
    auto s = make_unique<Student>("Karan", 22);
    // even if exception thrown → automatically cleaned up
    s->doSomething();
}  // auto-deleted here
```

### Java Memory Management:
```java
// All objects are on the heap
Student s = new Student("Karan", 22);  // heap

// No manual cleanup — Java has Garbage Collector (GC)
// GC automatically frees memory when objects are no longer referenced

// Tips:
// 1. Set references to null when done
s = null;
// 2. Use try-with-resources for I/O
try (BufferedReader br = new BufferedReader(new FileReader("file.txt"))) {
    // use br
}  // auto-closed
```

### Python Memory Management:
```python
# Reference counting
import sys

a = [1, 2, 3]
print(sys.getrefcount(a))  # 2 (a + getrefcount parameter)

b = a  # reference count increases
print(sys.getrefcount(a))  # 3

del b  # reference count decreases
print(sys.getrefcount(a))  # 2

# When ref count reaches 0 → memory freed immediately
# Python also has a cyclic GC for circular references
```

---

## 9. C++ Specific Concepts

### Pointers and References:
```cpp
int x = 10;

// Pointer — stores address, can be null, can be reassigned
int* ptr = &x;      // ptr points to x
*ptr = 20;          // x is now 20
ptr = nullptr;      // can be null

// Reference — alias for existing variable, cannot be null, cannot be reassigned
int& ref = x;       // ref is another name for x
ref = 30;           // x is now 30
// int& ref2;       // ❌ ERROR: reference must be initialized
// ref = &y;        // ❌ ERROR: can't reassign reference
```

### `const` Keyword:
```cpp
const int x = 10;          // x can't be changed
// x = 20;                 // ❌ ERROR

const int* ptr = &x;       // pointer to const int (can't change value through ptr)
// *ptr = 20;              // ❌
ptr = &y;                   // ✅ can change what ptr points to

int* const ptr2 = &x;      // const pointer (can't change what ptr2 points to)
*ptr2 = 20;                 // ✅ can change value
// ptr2 = &y;              // ❌ can't reassign

const int* const ptr3 = &x; // both const
// *ptr3 = 20;             // ❌
// ptr3 = &y;              // ❌
```

**Mnemonic:** Read right-to-left:
- `const int* ptr` → "ptr is a pointer to a const int"
- `int* const ptr` → "ptr is a const pointer to int"

### `static` Keyword:
```cpp
class Student {
    static int count;      // shared across ALL objects
    int id;
public:
    Student() { id = ++count; }
    static int getCount() { return count; }  // can access without object
};

int Student::count = 0;  // initialize

Student s1, s2, s3;
cout << Student::getCount();  // 3 — called on class, not object
```

### `volatile` Keyword:
```cpp
// Tells compiler: "this variable can change unexpectedly"
// Don't optimize reads/writes to this variable

volatile int sensor_reading;  // hardware might change this

// Without volatile: compiler might optimize to:
// int cached = sensor_reading;
// while (true) { use cached; }  // reads once, uses stale value!

// With volatile: compiler reads from memory every time
while (true) {
    int val = sensor_reading;  // reads fresh value each time
    process(val);
}
```

### `mutable` Keyword:
```cpp
class Logger {
    mutable int access_count = 0;  // can be modified even in const methods
public:
    void log(string msg) const {
        access_count++;  // ✅ allowed because mutable
        cout << msg;
    }
    int getAccessCount() const { return access_count; }
};
```

### Friend Function/Class:
```cpp
class BankAccount {
    double balance;
    friend void audit(BankAccount& acc);  // audit can access private members
    friend class Auditor;  // Auditor can access all private members
};

void audit(BankAccount& acc) {
    cout << acc.balance;  // ✅ allowed
}
```

### Pass by Value vs Reference vs Pointer:
```cpp
void byValue(int x) {         // copy made, original unchanged
    x = 100;
}

void byReference(int& x) {    // alias, original changed
    x = 100;
}

void byPointer(int* x) {      // pointer, original changed
    *x = 100;
}

int main() {
    int a = 5;
    byValue(a);       // a is still 5
    byReference(a);   // a is now 100
    byPointer(&a);    // a is now 100
}
```

### Templates:
```cpp
// Generic programming — write code that works with any type
template <typename T>
T findMax(T a, T b) {
    return (a > b) ? a : b;
}

cout << findMax(3, 7);        // 7
cout << findMax(3.5, 2.1);    // 3.5
cout << findMax<string>("abc", "xyz");  // "xyz"
```

---

## 10. Java Specific Concepts

### JVM, JRE, JDK:
```
JDK (Java Development Kit) — everything to develop
├── JRE (Java Runtime Environment) — everything to run
│   ├── JVM (Java Virtual Machine) — executes bytecode
│   └── Core Libraries (java.lang, java.util, etc.)
├── Compiler (javac)
├── Debugger
└── Other dev tools
```

### JVM Memory:
```
JVM Memory Structure:
├── Heap — objects and arrays (GC manages this)
│   ├── Young Generation (Eden + Survivor spaces)
│   └── Old Generation (Tenured space)
├── Stack — method calls, local variables (per thread)
├── Method Area — class metadata, static variables
├── PC Register — current instruction address (per thread)
└── Native Method Stack — for JNI calls
```

### Garbage Collection:
```java
// Java GC automatically reclaims memory
class Demo {
    public static void main(String[] args) {
        Object obj = new Object();  // allocated on heap
        obj = null;                 // eligible for GC
        System.gc();                // request GC (not guaranteed)
    }
}

// GC algorithms:
// 1. Serial GC — single thread, stop-the-world
// 2. Parallel GC — multiple threads, stop-the-world
// 3. G1 GC — most common, divides heap into regions
// 4. ZGC — ultra-low latency (<10ms pauses)
```

### `final`, `finally`, `finalize()`:
```java
// final — constant, can't be changed
final int MAX = 100;
// MAX = 200;  // ❌ Compile error

// finally — always executes after try-catch
try {
    int x = 10 / 0;
} catch (ArithmeticException e) {
    System.out.println("Error");
} finally {
    System.out.println("Always runs");  // even if exception occurs
}

// finalize() — called by GC before destroying object (DEPRECATED)
@Override
protected void finalize() throws Throwable {
    // cleanup code
    super.finalize();
}
```

### Autoboxing and Unboxing:
```java
// Autoboxing: primitive → wrapper
Integer x = 100;      // int → Integer (auto)

// Unboxing: wrapper → primitive
int y = x;             // Integer → int (auto)

// Useful with generics
List<Integer> list = new ArrayList<>();
list.add(42);          // autoboxing: int → Integer
int val = list.get(0); // unboxing: Integer → int
```

### String Pool:
```java
String s1 = "Hello";          // created in String Pool
String s2 = "Hello";          // references same Pool object
String s3 = new String("Hello");  // created on heap (NOT in Pool)

System.out.println(s1 == s2);      // true (same reference)
System.out.println(s1 == s3);      // false (different objects)
System.out.println(s1.equals(s3)); // true (same content)

// Always use .equals() for String comparison, not ==
```

### Immutable Strings:
```java
String s = "Hello";
s = s + " World";  // creates NEW String object, original unchanged

// Why immutable?
// 1. Security — can't modify class names, URLs, etc.
// 2. Thread safety — immutable objects are inherently thread-safe
// 3. String Pool — only works because strings can't change
// 4. Hashing — hash code can be cached
```

### Exception Handling:
```java
// Exception hierarchy
Throwable
├── Error (unrecoverable: OutOfMemoryError, StackOverflowError)
└── Exception
    ├── Checked Exception (must handle: IOException, SQLException)
    └── Unchecked Exception (runtime: NullPointerException, ArrayIndexOutOfBoundsException)
        └── RuntimeException

// try-catch-finally
try {
    FileReader fr = new FileReader("file.txt");
} catch (FileNotFoundException e) {
    System.out.println("File not found");
} finally {
    System.out.println("Cleanup");
}

// try-with-resources (Java 7+)
try (FileReader fr = new FileReader("file.txt")) {
    // use fr
}  // auto-closed — no need for finally
```

---

## 11. Python Specific Concepts

### Dynamic Typing:
```python
x = 10          # x is int
x = "hello"     # x is now str — no error!
x = [1, 2, 3]   # x is now list

# In C++/Java this would be a compile error
# In Python, variables are just labels pointing to objects
```

### List Comprehensions:
```python
# Traditional
squares = []
for i in range(10):
    squares.append(i ** 2)

# List comprehension
squares = [i ** 2 for i in range(10)]

# With condition
evens = [i for i in range(20) if i % 2 == 0]

# Nested
matrix = [[i * j for j in range(3)] for i in range(3)]
```

### Decorators:
```python
def timer(func):
    import time
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"{func.__name__} took {end-start:.4f}s")
        return result
    return wrapper

@timer
def slow_function():
    import time
    time.sleep(1)

slow_function()  # prints: slow_function took 1.0012s
```

### Generators:
```python
def fibonacci():
    a, b = 0, 1
    while True:
        yield a  # yields value without destroying state
        a, b = b, a + b

# Lazy evaluation — generates values on demand
fib = fibonacci()
print(next(fib))  # 0
print(next(fib))  # 1
print(next(fib))  # 1

# Memory efficient — doesn't store all values in memory
```

### Lambda Functions:
```python
# Regular function
def add(a, b):
    return a + b

# Lambda (anonymous function)
add = lambda a, b: a + b

# Common with higher-order functions
numbers = [3, 1, 4, 1, 5, 9]
sorted_numbers = sorted(numbers, key=lambda x: -x)  # descending
```

### `*args` and `**kwargs`:
```python
def func(*args, **kwargs):
    print(args)    # tuple of positional arguments
    print(kwargs)  # dictionary of keyword arguments

func(1, 2, 3, name="Karan", age=22)
# (1, 2, 3)
# {'name': 'Karan', 'age': 22}
```

### Duck Typing:
```python
# "If it walks like a duck and quacks like a duck, it's a duck"
# Python doesn't check types — it checks behavior

class Duck:
    def quack(self): print("Quack!")
    def walk(self): print("Walking")

class Person:
    def quack(self): print("I'm quacking like a duck!")
    def walk(self): print("Walking normally")

def duck_test(thing):
    thing.quack()
    thing.walk()

duck_test(Duck())    # works
duck_test(Person())  # works — no inheritance needed!
```

### Context Managers:
```python
# Using 'with' statement
with open("file.txt", "r") as f:
    content = f.read()
# file is automatically closed — even if exception occurs

# Custom context manager
class DatabaseConnection:
    def __enter__(self):
        self.conn = connect_to_db()
        return self.conn
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        self.conn.close()

with DatabaseConnection() as conn:
    conn.execute("SELECT * FROM users")
# connection auto-closed
```

### GIL (Global Interpreter Lock):
```python
# GIL is a mutex that allows only ONE thread to execute Python bytecode at a time
# This means:
# - threading doesn't help with CPU-bound tasks
# - multiprocessing does help (each process has its own GIL)
# - I/O-bound tasks still benefit from threading (GIL released during I/O)

import threading
import multiprocessing

# For CPU-bound: use multiprocessing
# For I/O-bound: use threading or asyncio
```

---

## 12. Comparison Table: C++ vs Java vs Python

| Feature | C++ | Java | Python |
|---------|-----|------|--------|
| **Typing** | Static | Static | Dynamic |
| **Compilation** | Compiled to machine code | Compiled to bytecode → JVM | Interpreted |
| **Memory Management** | Manual (new/delete) | Automatic (GC) | Automatic (ref counting + GC) |
| **Multiple Inheritance** | Yes | No (interfaces only) | Yes (MRO) |
| **Pointers** | Yes | No (references only) | No |
| **Speed** | Fastest | Medium | Slowest |
| **Null** | `nullptr` | `null` | `None` |
| **Main Use** | Systems, games, embedded | Enterprise, Android | ML, scripting, web |
| **Learning Curve** | Steep | Medium | Easy |
| **Concurrency** | threads, async | threads, async | GIL limits threading |
| **Package Manager** | vcpkg, Conan | Maven, Gradle | pip, conda |
| **Error Handling** | Exceptions | Checked + Unchecked exceptions | Exceptions (all unchecked) |
| **Code Verbose** | Medium | High | Low |

---

## 13. Top 30 Interview Questions & Answers

### OOPs Concepts

**Q1: What is the difference between abstraction and encapsulation?**
> **Abstraction** hides *complexity* — it shows only essential features to the user (like a car's steering wheel hiding the engine). **Encapsulation** hides *data* — it bundles data with methods and restricts access (like a capsule wrapping medicine). Abstraction is about *what* an object does, encapsulation is about *how* it protects its internal state.

**Q2: What is polymorphism? What are its types?**
> Polymorphism means "many forms" — same interface, different implementations. Two types: (1) **Compile-time** (method overloading) — same method name, different parameters, resolved at compile time. (2) **Runtime** (method overriding) — child redefines parent's method, which version runs is decided at runtime via virtual functions/vtable.

**Q3: Why doesn't Java support multiple inheritance?**
> Because of the **Diamond Problem**. If class D extends both B and C, and both B and C extend A with the same method, D doesn't know which version to inherit. Java avoids this by not allowing multiple class inheritance. But Java supports multiple **interface** inheritance (interfaces have no implementation, so no ambiguity).

**Q4: What is the difference between an abstract class and an interface?**
> | Feature | Abstract Class | Interface |
> |---------|---------------|-----------|
> | Methods | Can have both abstract and concrete | Only abstract (Java 8+: default methods) |
> | Variables | Can have instance variables | Only public static final constants |
> | Constructor | Can have | Cannot have |
> | Multiple inheritance | One class only | Multiple interfaces |
> | Use when | Classes share common code | Classes share a contract |

**Q5: What is the diamond problem? How do different languages handle it?**
> When a class inherits from two classes that both inherit from the same base class, creating a diamond-shaped inheritance hierarchy. The child doesn't know which version of the base class's methods to use. C++ allows it but the programmer must explicitly resolve ambiguity (`B::show()` vs `C::show()`). Java prevents it by not supporting multiple class inheritance. Python uses MRO (Method Resolution Order) — C3 linearization algorithm to determine the order.

### C++ Specific

**Q6: What is a virtual function? Why is it needed?**
> A virtual function is a member function declared with `virtual` in the base class that can be overridden in derived classes. It enables **runtime polymorphism** — the correct function is called based on the actual object type, not the pointer type. Without `virtual`, C++ uses static binding and calls the base class version even for derived class objects.

**Q7: What is a vtable?**
> A virtual table (vtable) is a lookup table of function pointers used to resolve virtual function calls at runtime. Each class with virtual functions has its own vtable. Each object contains a hidden `vptr` (virtual pointer) that points to its class's vtable. When a virtual function is called, the program follows: `object → vptr → vtable → function pointer → actual function`.

**Q8: What is the difference between `new`/`delete` and `malloc`/`free`?**
> | Feature | new/delete | malloc/free |
> |---------|-----------|-------------|
> | Language | C++ | C |
> | Constructor | Calls constructor | Does NOT call constructor |
> | Type safe | Yes (returns typed pointer) | No (returns `void*`) |
> | Size calculation | Automatic | Manual (`sizeof`) |
> | Failure | Throws `std::bad_alloc` | Returns `NULL` |

**Q9: What are smart pointers? Why use them?**
> Smart pointers are wrapper classes that automatically manage dynamic memory. They prevent memory leaks by calling `delete` when they go out of scope. Types: `unique_ptr` (single ownership), `shared_ptr` (reference-counted shared ownership), `weak_ptr` (non-owning observer). They follow RAII (Resource Acquisition Is Initialization) — resources are tied to object lifetime.

**Q10: What is RAII?**
> Resource Acquisition Is Initialization — a C++ design pattern where resource lifetime is tied to object lifetime. Resources (memory, files, locks) are acquired in the constructor and released in the destructor. Since destructors are called automatically when objects go out of scope, resources are always cleaned up, even if exceptions are thrown. Smart pointers, `lock_guard`, and file streams all follow RAII.

### Java Specific

**Q11: What is the difference between `==` and `.equals()`?**
> `==` compares **references** (whether two variables point to the same object in memory). `.equals()` compares **content** (whether two objects have the same value). For Strings: `String s1 = "Hello"; String s2 = "Hello";` — `s1 == s2` is true (String Pool), but `s1 == new String("Hello")` is false. Always use `.equals()` for content comparison.

**Q12: What is the String Pool?**
> A special area in the Java heap where String literals are stored. When you create a String literal, Java checks the pool first — if the same string exists, it returns the existing reference instead of creating a new object. This saves memory. `new String("Hello")` always creates a new object outside the pool. Strings in the pool can be shared safely because they're immutable.

**Q13: Why are Strings immutable in Java?**
> Several reasons: (1) **Security** — class names, file paths, network URLs can't be tampered with. (2) **Thread safety** — immutable objects are inherently thread-safe. (3) **String Pool** — only works because strings can't change after creation. (4) **Hashing** — hash code can be cached since value never changes. (5) **Performance** — `StringBuilder` can optimize string operations without affecting original strings.

**Q14: What is the difference between `ArrayList` and `LinkedList`?**
> | Feature | ArrayList | LinkedList |
> |---------|-----------|------------|
> | Structure | Dynamic array | Doubly linked list |
> | Access | O(1) random access | O(n) sequential |
> | Insert/Delete at end | O(1) amortized | O(1) |
> | Insert/Delete at middle | O(n) (shifting) | O(n) (finding) + O(1) (inserting) |
> | Memory | Less (contiguous) | More (node pointers) |
> | Cache friendly | Yes | No |

**Q15: What is the difference between `HashMap` and `TreeMap`?**
> `HashMap` — O(1) get/put, unordered, allows null keys. `TreeMap` — O(log n) get/put, sorted by key (uses Red-Black tree), no null keys. Use HashMap for speed, TreeMap when you need sorted order.

**Q16: What is multithreading in Java?**
> Multithreading is executing multiple threads concurrently within a single process. Each thread has its own stack but shares the heap. Java provides `Thread` class and `Runnable` interface. `synchronized` keyword prevents race conditions. `wait()`, `notify()`, `notifyAll()` for inter-thread communication. Java 5+ provides `ExecutorService`, `ConcurrentHashMap`, `CountDownLatch` etc. for easier concurrency.

**Q17: What is a deadlock? How to prevent it?**
> Deadlock occurs when two or more threads are blocked forever, each waiting for the other to release a resource. Four conditions must hold: (1) Mutual exclusion, (2) Hold and wait, (3) No preemption, (4) Circular wait. Prevention: always acquire locks in a consistent order, use timeouts, avoid nested locks, use `tryLock()` with timeout.

### Python Specific

**Q18: What is the GIL? Why does it exist?**
> GIL (Global Interpreter Lock) is a mutex in CPython that allows only one thread to execute Python bytecode at a time. It exists because CPython's memory management (reference counting) is not thread-safe. The GIL makes single-threaded programs faster and simplifies memory management. For CPU-bound tasks, use `multiprocessing` (each process has its own GIL). For I/O-bound tasks, `threading` still works (GIL is released during I/O).

**Q19: What is the difference between a list and a tuple?**
> Lists are **mutable** (can be modified after creation), tuples are **immutable** (cannot be changed). Lists use `[]`, tuples use `()`. Tuples are faster and use less memory. Tuples can be dictionary keys (hashable), lists cannot. Use tuples for fixed collections, lists when you need to modify elements.

**Q20: What is a dictionary? How does it work internally?**
> A dictionary is a hash map — key-value pairs with O(1) average lookup. Python 3.7+ maintains insertion order. Internally uses an open addressing scheme with perturbation for collision resolution. Keys must be hashable (immutable). Example: `d = {"name": "Karan", "age": 22}`.

**Q21: What are decorators?**
> Decorators are functions that modify other functions' behavior without changing their code. They take a function as input and return a modified function. The `@decorator` syntax is syntactic sugar for `func = decorator(func)`. Common uses: logging, timing, authentication, caching (`@lru_cache`).

**Q22: What is the difference between `__init__` and `__new__`?**
> `__new__` creates the instance (called first, is a static method). `__init__` initializes the instance (called after `__new__`, takes `self`). `__new__` returns the new object, `__init__` returns nothing. You override `__new__` for immutable types (like subclassing `str` or `int`).

**Q23: What is monkey patching?**
> Dynamically modifying a class or module at runtime. Example: `import math; math.sqrt = lambda x: x*x` — replaces the sqrt function. It's powerful but dangerous — can cause unexpected behavior and is hard to debug. Use only when absolutely necessary.

### SQL / DBMS (Bonus)

**Q24: What is the difference between WHERE and HAVING?**
> `WHERE` filters rows **before** grouping (before `GROUP BY`). `HAVING` filters groups **after** grouping (after `GROUP BY`). You can't use aggregate functions in `WHERE` but you can in `HAVING`.

**Q25: What are ACID properties?**
> **Atomicity** — all operations succeed or all fail (no partial). **Consistency** — database goes from one valid state to another. **Isolation** — concurrent transactions don't interfere. **Durability** — committed data survives crashes.

### System Design (Bonus)

**Q26: What is a load balancer?**
> A load balancer distributes incoming network traffic across multiple servers. Algorithms: Round Robin (equal distribution), Least Connections (sends to least busy), IP Hash (same client → same server). Examples: Nginx, HAProxy, AWS ELB.

**Q27: What is caching?**
> Storing frequently accessed data in fast storage (RAM) to avoid expensive database/compute operations. Levels: Browser cache, CDN cache, Application cache (Redis/Memcached), Database query cache. Cache invalidation is one of the hardest problems in CS.

**Q28: What is the CAP theorem?**
> In a distributed system, you can only guarantee 2 of 3: **Consistency** (every read gets latest write), **Availability** (every request gets a response), **Partition Tolerance** (system works despite network failures). Since network partitions are unavoidable, you choose between CP (consistent but may be unavailable) and AP (available but may be inconsistent).

### General

**Q29: What is Big O notation?**
> Big O describes the **worst-case** time/space complexity of an algorithm as input grows. Common: O(1) constant, O(log n) logarithmic, O(n) linear, O(n log n) linearithmic, O(n²) quadratic, O(2ⁿ) exponential. Always focus on the dominant term.

**Q30: Difference between stack and heap memory?**
> **Stack** — fast, automatic management, stores local variables, limited size, LIFO. **Heap** — slow, manual management (C++) or GC (Java/Python), stores dynamic objects, large size, no particular order. Stack overflow happens when recursion is too deep. Heap overflow (out of memory) happens when too many objects are allocated.

---

*This covers ~90% of OOPs and language questions asked in interviews. Practice explaining each concept out loud — that's what matters in the actual interview.*
