# Inheritance

## Table of Contents

- [Core concepts](#core-concepts)
- [Method resolution and the diamond problem](#method-resolution-and-the-diamond-problem)
- [Composition vs inheritance](#composition-vs-inheritance)
- [Common Interview Questions](#common-interview-questions)
- [Common mistakes beginners make](#common-mistakes-beginners-make)
- [Quick revision summary](#quick-revision-summary)
- [Tips and Edge Cases](#tips-and-edge-cases)
- [Further Reading](#further-reading)


Inheritance is the IS-A relationship and a favorite OOP interview topic at 15-20 LPA companies. Interviewers probe method resolution, the diamond problem in multiple inheritance, and the composition-vs-inheritance judgment call. Think of a family tree: a child inherits traits from a parent but adds their own. In code, a subclass inherits behavior from a superclass — and can override or extend it.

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

Why does the subclass call `super().__init__()`? Because the parent's constructor sets up the state the parent's methods rely on. Skip it and `self.name` may never exist. This is the most common Python inheritance bug.

## Method resolution and the diamond problem

- Single inheritance: method lookup walks the chain, subclass wins.
- Multiple inheritance (Python, C++): the diamond problem - class D inherits B and C, both inheriting A. Which `speak` wins?
- Python resolves this with **MRO (Method Resolution Order)** - C3 linearization. `class D(B, C)` gives MRO `D -> B -> C -> A -> object`.
- Java avoids the diamond problem for classes by disallowing multiple inheritance, but allows multiple interfaces (default methods still get explicit rules).

The interview answer for the diamond problem: name it, show the MRO, and say Java sidesteps it for classes while allowing interface multiple-inheritance. That covers the full depth expected.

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

The decision rule: inheritance when you genuinely need to be substitutable for the parent (polymorphism relies on it — see [polymorphism](polymorphism.md)); composition when you just want to reuse behavior. When in doubt, compose.

## Common Interview Questions

- Why is multiple inheritance problematic? (diamond problem, MRO)
- Inheritance vs composition - when to use which?
- Can a subclass reduce the visibility of an inherited method? (Java: no)
- What is the difference between IS-A and HAS-A?
- How does Python decide which method runs in multiple inheritance?

## Common mistakes beginners make

- Using inheritance for code reuse when the IS-A test fails (a Car is not an Engine).
- Forgetting `super().__init__()` in Python subclasses.
- Deep inheritance trees (5+ levels) that become impossible to reason about.
- Ignoring Liskov: a subclass that breaks the parent's contract breaks every caller.
- Claiming Java "has no multiple inheritance" without mentioning interfaces.

## Quick revision summary

- IS-A -> inheritance; HAS-A -> composition. Favor composition.
- Diamond problem: D(B, C) with shared ancestor A; Python MRO resolves it.
- Subclass constructors must call `super().__init__()`.
- Liskov: subclass must remain substitutable for its parent.

## Tips and Edge Cases

- Run the IS-A/HAS-A test out loud before choosing inheritance.
- Prefer interfaces/abstract bases for contracts and composition for code reuse.
- When overriding, preserve the parent contract (Liskov): the subclass must be substitutable.
- Mention the fragile base class problem when defending composition.
- Inheritance + overriding is the engine of runtime polymorphism — see [overloading and overriding](overloading_overriding.md).

## Further Reading

- [Inheritance in Java - GeeksforGeeks](https://www.geeksforgeeks.org/inheritance-in-java/) - Types and syntax.
- [Python Inheritance - Python Docs](https://docs.python.org/3/tutorial/classes.html#inheritance) - MRO and multiple inheritance.
- [Composition over Inheritance - Wikipedia](https://en.wikipedia.org/wiki/Composition_over_inheritance) - The design rule.
- [Multiple Inheritance - Wikipedia](https://en.wikipedia.org/wiki/Multiple_inheritance) - Diamond problem detail.

## Related Topics

- [polymorphism.md](polymorphism.md)
- [abstraction.md](abstraction.md)
- [overloading_overriding.md](overloading_overriding.md)
- [classes_objects.md](classes_objects.md)
- [low_level_design.md](../system_design/low_level_design.md)

*Generated by job-prep-cli on 2026-08-05.*
