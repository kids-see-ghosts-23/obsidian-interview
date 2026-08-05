# Abstraction

## Table of Contents

- [Core concepts](#core-concepts)
- [Abstract class vs interface](#abstract-class-vs-interface)
- [Design-by-contract](#design-by-contract)
- [Common Interview Questions](#common-interview-questions)
- [Common mistakes beginners make](#common-mistakes-beginners-make)
- [Quick revision summary](#quick-revision-summary)
- [Tips and Edge Cases](#tips-and-edge-cases)
- [Further Reading](#further-reading)


Abstraction - exposing what an object does while hiding how it does it - is the principle that makes large codebases manageable. Interviews at 15-20 LPA companies test it via abstract classes, interfaces and the classic "abstraction vs encapsulation" question. Think of a car: you turn the wheel and press the pedals (the interface), completely ignoring the engine, gearbox and fuel system underneath (the implementation).

## Core concepts

- Abstraction hides implementation complexity behind a clean contract: the caller knows the `what`, not the `how`.
- Everyday examples: a car's steering wheel (interface) hides the engine (implementation); a `Database` interface hides whether it is MySQL or Postgres.
- Two implementation tools:
  - **Abstract classes**: may contain both abstract and concrete methods, and state; single inheritance in Java.
  - **Interfaces** (Java) / abstract base classes (Python ABCs): define the contract only; multiple allowed.

```python
from abc import ABC, abstractmethod

class Notifier(ABC):
    @abstractmethod
    def send(self, message): ...

class EmailNotifier(Notifier):
    def send(self, message):
        print(f"Email: {message}")

class SmsNotifier(Notifier):
    def send(self, message):
        print(f"SMS: {message}")
```

The callers depend on `Notifier`, not on Email or SMS — swapping implementations requires zero caller changes. This is dependency inversion in action and it is exactly how the Strategy pattern works in [low-level design](../system_design/low_level_design.md).

## Abstract class vs interface

- Abstract class: shared code + contract, IS-A with partial implementation, one superclass.
- Interface: pure contract, multiple inheritance of behavior, decouples fully.
- Java 8+ allows default methods in interfaces; the line has blurred, but the intent differs: abstract class = "template with shared state", interface = "capability contract".
- Python has no `interface` keyword; ABCs with `@abstractmethod` play the role.

Rule of thumb: share state or partial code -> abstract class; define a capability multiple unrelated classes have (payable, notifiable) -> interface/ABC.

## Design-by-contract

- Abstraction enables "design by contract": callers depend on the contract; implementations can change freely as long as they honor it.
- This is what makes dependency injection and testing (mock/fake implementations) possible.
- Combined with [polymorphism](polymorphism.md), abstraction is what lets one interface serve many implementations.

## Common Interview Questions

- Abstraction vs encapsulation - the most asked pair. (Encapsulation hides data; abstraction hides implementation. Encapsulation = how; abstraction = what.)
- Abstract class vs interface - when to use each.
- Can you instantiate an abstract class? (No.)
- Why does abstraction improve maintainability?
- Give a real-world example of abstraction in your projects.

## Common mistakes beginners make

- Saying abstraction and encapsulation are the same (they are complementary, not synonyms).
- Trying to instantiate an abstract class (compile error in Java; runtime error in Python until all abstract methods are implemented).
- Over-abstracting: an interface for a single implementation adds ceremony, not value.
- Exposing implementation details in method signatures (leaky abstractions).
- Using concrete types everywhere and losing the ability to swap implementations.

## Quick revision summary

- Abstraction = contract (what), hiding implementation (how).
- Abstract class = template with state; interface/ABC = pure capability contract.
- Design-by-contract enables DI, mocking, and Open/Closed extension.
- Encapsulation hides data; abstraction hides implementation.

## Tips and Edge Cases

- In Python, a class with an `@abstractmethod` cannot be instantiated until all abstract methods are implemented - mention it.
- Reach for interfaces/ABCs when multiple unrelated classes share a capability (payable, notifiable, persistable).
- Abstract classes are the base for template-method patterns; interfaces for strategy patterns.
- Answer the abstraction-vs-encapsulation question with a concrete example, not definitions only.
- Abstraction builds on [inheritance](inheritance.md) — contracts are typically expressed through the inheritance hierarchy.

## Further Reading

- [Abstraction in Java - GeeksforGeeks](https://www.geeksforgeeks.org/abstraction-in-java/) - Abstract classes and interfaces.
- [Abstraction (Computer Science) - Wikipedia](https://en.wikipedia.org/wiki/Abstraction_(computer_science)) - Conceptual foundation.
- [abc - Python Docs](https://docs.python.org/3/library/abc.html) - Abstract base classes in Python.
- [Interface vs Abstract Class - Baeldung](https://www.baeldung.com/java-interface-vs-abstract-class) - Java-specific comparison.

## Related Topics

- [encapsulation.md](encapsulation.md)
- [inheritance.md](inheritance.md)
- [polymorphism.md](polymorphism.md)
- [low_level_design.md](../system_design/low_level_design.md)

*Generated by job-prep-cli on 2026-08-05.*
