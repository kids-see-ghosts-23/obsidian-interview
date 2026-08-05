# Abstraction

Abstraction - exposing what an object does while hiding how it does it - is the principle that makes large codebases manageable. Interviews at 15-20 LPA companies test it via abstract classes, interfaces and the classic "abstraction vs encapsulation" question.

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

## Abstract class vs interface

- Abstract class: shared code + contract, IS-A with partial implementation, one superclass.
- Interface: pure contract, multiple inheritance of behavior, decouples fully.
- Java 8+ allows default methods in interfaces; the line has blurred, but the intent differs: abstract class = "template with shared state", interface = "capability contract".
- Python has no `interface` keyword; ABCs with `@abstractmethod` play the role.

## Design-by-contract

- Abstraction enables "design by contract": callers depend on the contract; implementations can change freely as long as they honor it.
- This is what makes dependency injection and testing (mock/fake implementations) possible.

## Common interview questions

- Abstraction vs encapsulation - the most asked pair. (Encapsulation hides data; abstraction hides implementation. Encapsulation = how; abstraction = what.)
- Abstract class vs interface - when to use each.
- Can you instantiate an abstract class? (No.)
- Why does abstraction improve maintainability?
- Give a real-world example of abstraction in your projects.

## Tips and edge cases

- In Python, a class with an `@abstractmethod` cannot be instantiated until all abstract methods are implemented - mention it.
- Reach for interfaces/ABCs when multiple unrelated classes share a capability (payable, notifiable, persistable).
- Abstract classes are the base for template-method patterns; interfaces for strategy patterns.
- Answer the abstraction-vs-encapsulation question with a concrete example, not definitions only.

## Further Reading

- [Abstraction in Java - GeeksforGeeks](https://www.geeksforgeeks.org/abstraction-in-java/) - Abstract classes and interfaces.
- [Abstraction (Computer Science) - Wikipedia](https://en.wikipedia.org/wiki/Abstraction_(computer_science)) - Conceptual foundation.
- [abc - Python Docs](https://docs.python.org/3/library/abc.html) - Abstract base classes in Python.
- [Interface vs Abstract Class - Baeldung](https://www.baeldung.com/java-interface-vs-abstract-class) - Java-specific comparison.
