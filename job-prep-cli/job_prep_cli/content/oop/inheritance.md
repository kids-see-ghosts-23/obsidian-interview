# Inheritance

Inheritance is the IS-A relationship and a favorite OOP interview topic at 15-20 LPA companies. Interviewers probe method resolution, the diamond problem in multiple inheritance, and the composition-vs-inheritance judgment call.

## Core concepts

- A subclass inherits attributes and methods from a superclass, then adds or overrides behavior.
- **IS-A** test: "a Dog IS-A Animal" - inheritance fits. "A Car HAS-A Engine" - that is composition, not inheritance.
- Constructors: a subclass constructor must call the parent constructor (explicitly in Java, via `super()`; in Python via `super().__init__()`).

```python
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        raise NotImplementedError

class Dog(Animal):
    def speak(self):
        return f"{self.name} says woof"
```

## Method resolution and the diamond problem

- Single inheritance: method lookup walks the chain, subclass wins.
- Multiple inheritance (Python, C++): the diamond problem - class D inherits B and C, both inheriting A. Which `speak` wins?
- Python resolves this with **MRO (Method Resolution Order)** - C3 linearization. `class D(B, C)` gives MRO `D -> B -> C -> A -> object`.
- Java avoids the diamond problem for classes by disallowing multiple inheritance, but allows multiple interfaces (default methods still get explicit rules).

## Composition vs inheritance

- **Favor composition over inheritance**: build objects from other objects (HAS-A) rather than deep inheritance trees.
- Composition is more flexible: behavior is assembled at runtime, no fragile parent coupling.
- Inheritance is right for genuine IS-A hierarchies with shared code (UI widget trees, exceptions).
- "Fragile base class" problem: changing a parent breaks all children silently.

```python
class Engine:
    def start(self): ...

class Car:                    # composition
    def __init__(self):
        self.engine = Engine()
```

## Common interview questions

- Why is multiple inheritance problematic? (diamond problem, MRO)
- Inheritance vs composition - when to use which?
- Can a subclass reduce the visibility of an inherited method? (Java: no)
- What is the difference between IS-A and HAS-A?
- How does Python decide which method runs in multiple inheritance?

## Tips and edge cases

- Run the IS-A/HAS-A test out loud before choosing inheritance.
- Prefer interfaces/abstract bases for contracts and composition for code reuse.
- When overriding, preserve the parent contract (Liskov): the subclass must be substitutable.
- Mention the fragile base class problem when defending composition.

## Further Reading

- [Inheritance in Java - GeeksforGeeks](https://www.geeksforgeeks.org/inheritance-in-java/) - Types and syntax.
- [Python Inheritance - Python Docs](https://docs.python.org/3/tutorial/classes.html#inheritance) - MRO and multiple inheritance.
- [Composition over Inheritance - Wikipedia](https://en.wikipedia.org/wiki/Composition_over_inheritance) - The design rule.
- [Multiple Inheritance - Wikipedia](https://en.wikipedia.org/wiki/Multiple_inheritance) - Diamond problem detail.
