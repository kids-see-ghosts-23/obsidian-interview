# Low-Level Design

Low-level design (LLD) rounds decide 15-20 LPA offers at product companies like Flipkart, Zomato and Swiggy. The expectation: model a real system (parking lot, elevator, splitwise) with clean OOP, SOLID principles and sensible design patterns - in 60-90 minutes.

## SOLID principles

- **S - Single Responsibility**: a class has one reason to change.
- **O - Open/Closed**: open for extension, closed for modification - add behavior via subclassing or composition, not by editing existing classes.
- **L - Liskov Substitution**: subclasses must be usable wherever their base class is expected.
- **I - Interface Segregation**: no client should depend on methods it does not use - split fat interfaces.
- **D - Dependency Inversion**: depend on abstractions, not concretions - inject dependencies.

During the LLD round, naming these principles while defending your design earns strong credit.

## Design patterns cheat sheet

- **Singleton**: one instance globally (database connection pool). Static `getInstance()`; beware thread safety.
- **Factory**: create objects without specifying the concrete class - a `create()` method switches on type.
- **Abstract Factory**: families of related objects.
- **Builder**: construct complex objects step by step (immutable configs, SQL query builders).
- **Observer**: one-to-many notification (pub-sub, event listeners).
- **Strategy**: swap algorithms at runtime behind an interface (payment methods, sorting strategies).
- **Decorator**: wrap objects to add behavior (streams, middleware).
- **Adapter**: make incompatible interfaces work together.

```python
from abc import ABC, abstractmethod

class PaymentStrategy(ABC):
    @abstractmethod
    def pay(self, amount): ...

class CardPayment(PaymentStrategy):
    def pay(self, amount):
        print(f"Paid {amount} via card")

class UpiPayment(PaymentStrategy):
    def pay(self, amount):
        print(f"Paid {amount} via UPI")
```

## UML essentials

- **Class diagram**: boxes with class name, attributes, methods; lines for inheritance (hollow arrow), composition (filled diamond), aggregation (empty diamond), dependency (dashed arrow).
- **Sequence diagram**: objects as lifelines, messages as arrows over time.
- Draw a class diagram before writing code - it structures the whole round.

## How to approach an LLD round

1. Restate requirements and clarify ambiguities (parking spots types, pricing rules).
2. List entities and their attributes; identify relationships.
3. Sketch the class diagram.
4. Implement core classes with the required operations.
5. Discuss extensibility: where would a new requirement plug in?
6. Mention threading/consistency only if the problem implies concurrency.

## Common interview questions

- Parking lot (vehicle types, pricing, floors) - the most common LLD.
- Elevator control system.
- Library/book management system.
- Splitwise / expense splitting.
- Design a vending machine.
- Design a chess game or snake and ladder.
- Ride-sharing booking flow (entities + state machine).

## Tips and edge cases

- Over-engineering is punished: solve the stated requirements cleanly, then mention extension points.
- Use enums for fixed sets (vehicle types, states) and interfaces for behaviors that vary.
- Make objects immutable where possible; use value objects for money (never floats).
- Practice 5-6 LLD problems on a whiteboard or editor before the interview.

## Further Reading

- [Design Patterns - Refactoring Guru](https://refactoring.guru/design-patterns) - The best pattern catalog with UML and code.
- [SOLID - Wikipedia](https://en.wikipedia.org/wiki/SOLID) - Principles explained.
- [Software Design Patterns - GeeksforGeeks](https://www.geeksforgeeks.org/software-design-patterns/) - Interview-oriented list.
- [Parking Lot Design - LeetCode Discuss](https://leetcode.com/discuss/interview-question/object-oriented-design/1235956/parking-lot-system-design) - Step-by-step walkthrough.
