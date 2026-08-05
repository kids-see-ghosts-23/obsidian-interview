# Classes and Objects

## Table of Contents

- [Core concepts](#core-concepts)
- [Memory model](#memory-model)
- [Instance vs class vs static members](#instance-vs-class-vs-static-members)
- [Modeling: nouns become classes, verbs become methods](#modeling-nouns-become-classes-verbs-become-methods)
- [Common Interview Questions](#common-interview-questions)
- [Common mistakes beginners make](#common-mistakes-beginners-make)
- [Quick revision summary](#quick-revision-summary)
- [Tips and Edge Cases](#tips-and-edge-cases)
- [Further Reading](#further-reading)


Classes and objects are the bedrock of OOP interviews at every 15-20 LPA company. Interviewers check that you can model real-world entities cleanly and that you understand constructors, `this`/`self`, and the memory model behind object creation. Think of a class as a cookie cutter and an object as a cookie: the cutter defines the shape once, and every cookie you stamp out has that same shape but its own decorations.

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

Notice the design instinct: `withdraw` refuses to create an invalid state. That instinct — objects must never exist in a broken state — is exactly what [encapsulation](encapsulation.md) formalizes.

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

The one-liner: `a = b` does not copy; it makes two names for one object. If the interviewer asks why mutating `b` changed `a`, this is the answer. Shallow vs deep copy explains the rest of the "unexpected mutation" family.

## Instance vs class vs static members

- **Instance members**: belong to one object (most attributes).
- **Class/static members**: shared across all instances (`@classmethod`, Java `static` fields).
- Use class-level state sparingly; shared mutable state across instances is a common source of bugs.

## Modeling: nouns become classes, verbs become methods

The modeling skill is what the "design a bank account / parking lot / movie ticket" questions test. Name the entities (BankAccount, Customer), give each the attributes it owns (owner, balance), and the behaviors that mutate them (deposit, withdraw). The entity breakdown for a parking lot is exactly the kind of thinking you will reuse in a [low-level design](../system_design/low_level_design.md) round.

## Common Interview Questions

- Design a class for a bank account / parking spot / movie ticket (modeling test).
- What is the difference between a class and an object?
- What happens in memory when you create an object?
- Why does copying an object sometimes mutate the original?
- Constructor chaining and default values.

## Common mistakes beginners make

- Confusing the blueprint (class) with an instance (object).
- Aliasing bugs from assuming `=` copies (it does not).
- Using class-level mutable state where instance state belongs.
- Ignoring validation in constructors, letting objects exist in invalid states.
- Forgetting to call the parent constructor in subclasses (see [inheritance](inheritance.md)).

## Quick revision summary

- Class = blueprint; object = instance; state + behavior bundled.
- Objects on the heap, references on the stack; `=` shares, it does not copy.
- Constructors set up valid state; validation belongs in the constructor.
- Nouns -> classes, verbs -> methods, relationships -> references.

## Tips and Edge Cases

- Model nouns (entities) as classes, verbs as methods - keep responsibilities small.
- Favor immutable objects for value-like entities (use dataclasses or final fields).
- Mention that shallow copy vs deep copy explains most "unexpected mutation" bugs.
- In interviews, sketch the attributes and methods before writing code.
- The four pillars (inheritance, polymorphism, encapsulation, abstraction) all build on this note — see the [OOP section](inheritance.md) for the rest.

## Further Reading

- [Classes and Objects in Java - GeeksforGeeks](https://www.geeksforgeeks.org/classes-objects-java/) - Java-specific walkthrough.
- [Python Classes Tutorial - Python Docs](https://docs.python.org/3/tutorial/classes.html) - Objects, `self`, inheritance.
- [Object-Oriented Programming - Wikipedia](https://en.wikipedia.org/wiki/Object-oriented_programming) - Conceptual foundation.
- [Shallow vs Deep Copy - Real Python](https://realpython.com/copying-python-objects/) - The alias-bug explainer.

## Related Topics

- [encapsulation.md](encapsulation.md)
- [inheritance.md](inheritance.md)
- [overloading_overriding.md](overloading_overriding.md)
- [low_level_design.md](../system_design/low_level_design.md)

*Generated by job-prep-cli on 2026-08-05.*
