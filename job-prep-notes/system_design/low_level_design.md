# Low-Level Design

## Table of Contents

- [SOLID principles (memorize with one-line examples)](#solid-principles-memorize-with-one-line-examples)
- [Design patterns cheat sheet](#design-patterns-cheat-sheet)
- [UML essentials](#uml-essentials)
- [How to approach an LLD round (the framework)](#how-to-approach-an-lld-round-the-framework)
- [Common Interview Questions](#common-interview-questions)
- [Common mistakes beginners make](#common-mistakes-beginners-make)
- [Quick revision summary](#quick-revision-summary)
- [Tips and Edge Cases](#tips-and-edge-cases)
- [Further Reading](#further-reading)


Low-level design (LLD) rounds decide 15-20 LPA offers at product companies like Flipkart, Zomato and Swiggy. The expectation: model a real system (parking lot, elevator, splitwise) with clean OOP, SOLID principles and sensible design patterns — in 60-90 minutes. Think of it as building with LEGO: the interviewer wants to see you pick the right bricks (classes), connect them cleanly (relationships), and make them easy to rearrange (extensibility). The OOP foundations live in the [OOP section](../oop/classes_objects.md) — revisit those notes if IS-A vs HAS-A feels shaky.

## SOLID principles (memorize with one-line examples)

- **S - Single Responsibility**: a class has one reason to change. A `UserService` should not also format PDFs.
- **O - Open/Closed**: open for extension, closed for modification - add behavior via subclassing or composition, not by editing existing classes.
- **L - Liskov Substitution**: subclasses must be usable wherever their base class is expected. A `Square extends Rectangle` that breaks `setWidth` semantics violates it.
- **I - Interface Segregation**: no client should depend on methods it does not use - split fat interfaces (a `Printer` interface with `scan()` forces copiers to implement scan).
- **D - Dependency Inversion**: depend on abstractions, not concretions - inject dependencies (constructor injection) instead of `new`-ing them inside.

During the LLD round, naming these principles while defending your design earns strong credit. Each one pairs naturally with an OOP concept: L with [inheritance](../oop/inheritance.md), D with [abstraction](../oop/abstraction.md), O with [polymorphism](../oop/polymorphism.md).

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

class PaymentStrategy(ABC):          # Strategy pattern
    @abstractmethod
    def pay(self, amount): ...

class CardPayment(PaymentStrategy):
    def pay(self, amount):
        print(f"Paid {amount} via card")

class UpiPayment(PaymentStrategy):
    def pay(self, amount):
        print(f"Paid {amount} via UPI")

# The checkout accepts ANY strategy — new payment methods plug in without
# touching the checkout code (this is the Open/Closed principle in action).
class Checkout:
    def __init__(self, strategy: PaymentStrategy):
        self.strategy = strategy
    def process(self, amount):
        self.strategy.pay(amount)
```

## UML essentials

- **Class diagram**: boxes with class name, attributes, methods; lines for inheritance (hollow arrow), composition (filled diamond), aggregation (empty diamond), dependency (dashed arrow).
- **Sequence diagram**: objects as lifelines, messages as arrows over time.
- Draw a class diagram before writing code - it structures the whole round.

## How to approach an LLD round (the framework)

1. Restate requirements and clarify ambiguities (parking spots types, pricing rules). Ask 3-4 scoping questions first — interviewers grade you on this.
2. List entities and their attributes; identify relationships (IS-A vs HAS-A — see [inheritance](../oop/inheritance.md) and [composition](../oop/encapsulation.md)).
3. Sketch the class diagram.
4. Implement core classes with the required operations.
5. Discuss extensibility: where would a new requirement plug in? (New vehicle type, new pricing rule, new notification channel.)
6. Mention threading/consistency only if the problem implies concurrency.

## Common Interview Questions

- Parking lot (vehicle types, pricing, floors) - the most common LLD.
- Elevator control system.
- Library/book management system.
- Splitwise / expense splitting.
- Design a vending machine.
- Design a chess game or snake and ladder.
- Ride-sharing booking flow (entities + state machine).

## Common mistakes beginners make

- Jumping to code without listing entities first.
- God classes that do everything (violates S and I).
- Using inheritance where composition fits (see the HAS-A test in [inheritance](../oop/inheritance.md)).
- Using floats for money — always use value objects/integers (paise/cents).
- Over-engineering: adding factories, observers and 6 patterns where the problem needs 3 clean classes.
- Ignoring extensibility — the interviewer always follows up with "now add X".

## Quick revision summary

- SOLID: one-liner each — S single job, O extend don't modify, L substitutable, I small interfaces, D depend on abstractions.
- Patterns to know cold: Singleton, Factory, Builder, Observer, Strategy, Decorator, Adapter.
- LLD flow: clarify -> entities -> class diagram -> code -> extensibility -> concurrency.
- Money = value objects; fixed sets = enums; varying behavior = interfaces.

## Tips and Edge Cases

- Over-engineering is punished: solve the stated requirements cleanly, then mention extension points.
- Use enums for fixed sets (vehicle types, states) and interfaces for behaviors that vary.
- Make objects immutable where possible; use value objects for money (never floats).
- Practice 5-6 LLD problems on a whiteboard or editor before the interview.
- A clean LLD maps directly to your [project architecture](../projects/project_architecture.md) — reuse the same layering instincts in both.

## Further Reading

- [Design Patterns - Refactoring Guru](https://refactoring.guru/design-patterns) - The best pattern catalog with UML and code.
- [SOLID - Wikipedia](https://en.wikipedia.org/wiki/SOLID) - Principles explained.
- [Software Design Patterns - GeeksforGeeks](https://www.geeksforgeeks.org/software-design-patterns/) - Interview-oriented list.
- [Parking Lot Design - LeetCode Discuss](https://leetcode.com/discuss/interview-question/object-oriented-design/1235956/parking-lot-system-design) - Step-by-step walkthrough.

## Related Topics

- [classes_objects.md](../oop/classes_objects.md)
- [inheritance.md](../oop/inheritance.md)
- [polymorphism.md](../oop/polymorphism.md)
- [high_level_design.md](high_level_design.md)
- [abstraction.md](../oop/abstraction.md)
- [encapsulation.md](../oop/encapsulation.md)
- [project_architecture.md](../projects/project_architecture.md)
- [company_wise_insights.md](../resume_interview/company_wise_insights.md)
- [project_based_design.md](project_based_design.md)

*Generated by job-prep-cli on 2026-08-05.*
