# Classes and Objects

Classes and objects are the bedrock of OOP interviews at every 15-20 LPA company. Interviewers check that you can model real-world entities cleanly and that you understand constructors, `this`/`self`, and the memory model behind object creation.

## Core concepts

- A **class** is a blueprint; an **object** is an instance created from it.
- Objects bundle **state** (attributes) and **behavior** (methods).
- **Constructors** initialize state at creation: `__init__` in Python, constructor with the class name in Java, `constructor()` in JavaScript.
- `this` (Java/JS) / `self` (Python) refers to the current instance inside methods.

```python
class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        return self.balance

    def withdraw(self, amount):
        if amount > self.balance:
            raise ValueError("Insufficient funds")
        self.balance -= amount
        return self.balance
```

## Memory model

- Objects live on the **heap**; local references/pointers live on the **stack**.
- In Java/C++, `new` allocates on the heap; in Python every object is heap-allocated and garbage-collected (refcounting + cycle collector).
- Assignment copies the **reference**, not the object - the classic alias bug:

```python
a = [1, 2, 3]
b = a          # same list
b.append(4)
print(a)       # [1, 2, 3, 4]
```

## Instance vs class vs static members

- **Instance members**: belong to one object (most attributes).
- **Class/static members**: shared across all instances (`@classmethod`, Java `static` fields).
- Use class-level state sparingly; shared mutable state across instances is a common source of bugs.

## Common interview questions

- Design a class for a bank account / parking spot / movie ticket (modeling test).
- What is the difference between a class and an object?
- What happens in memory when you create an object?
- Why does copying an object sometimes mutate the original?
- Constructor chaining and default values.

## Tips and edge cases

- Model nouns (entities) as classes, verbs as methods - keep responsibilities small.
- Favor immutable objects for value-like entities (use dataclasses or final fields).
- Mention that shallow copy vs deep copy explains most "unexpected mutation" bugs.
- In interviews, sketch the attributes and methods before writing code.

## Further Reading

- [Classes and Objects in Java - GeeksforGeeks](https://www.geeksforgeeks.org/classes-objects-java/) - Java-specific walkthrough.
- [Python Classes Tutorial - Python Docs](https://docs.python.org/3/tutorial/classes.html) - Objects, `self`, inheritance.
- [Object-Oriented Programming - Wikipedia](https://en.wikipedia.org/wiki/Object-oriented_programming) - Conceptual foundation.
- [Shallow vs Deep Copy - Real Python](https://realpython.com/copying-python-objects/) - The alias-bug explainer.
