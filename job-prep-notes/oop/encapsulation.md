# Encapsulation

## Table of Contents

- [Core concepts](#core-concepts)
- [Access modifiers by language](#access-modifiers-by-language)
- [Getters and setters vs direct access](#getters-and-setters-vs-direct-access)
- [Common Interview Questions](#common-interview-questions)
- [Common mistakes beginners make](#common-mistakes-beginners-make)
- [Quick revision summary](#quick-revision-summary)
- [Tips and Edge Cases](#tips-and-edge-cases)
- [Further Reading](#further-reading)


Encapsulation - bundling data with the methods that operate on it, and hiding internal state - is the OOP principle that most directly connects to writing production-safe code. Expect at least one question about it in 15-20 LPA interviews. Think of a vending machine: you press a button and get a snack, but you never touch the internal gears. The machine hides how it works and only exposes safe operations.

## Core concepts

Encapsulation has two halves:

1. **Bundling**: an object holds its state and behavior together.
2. **Data hiding**: internal state is private; access happens only through controlled methods.

Benefits to state: preventing invalid states, decoupling callers from implementation changes, and enabling validation/logging at the boundary.

```python
class Temperature:
    def __init__(self, celsius):
        self._celsius = celsius          # convention: "protected"

    def to_fahrenheit(self):
        return self._celsius * 9 / 5 + 32

    @property
    def celsius(self):
        return self._celsius

    @celsius.setter
    def celsius(self, value):
        if value < -273.15:
            raise ValueError("Below absolute zero")
        self._celsius = value
```

The setter is the star: you cannot put a temperature below absolute zero into this object, no matter how hard callers try. That is the real reason encapsulation matters — it makes invalid states impossible instead of merely discouraged.

## Access modifiers by language

- **Java**: `private` (class only), `protected` (package + subclasses), `public` (everyone), package-private (default). Enforced by the compiler.
- **Python**: conventions only - `_x` (protected, don't touch), `__x` (name-mangled to `_Class__x`). Nothing is truly private; encapsulation is by convention and `property` is the idiomatic gate.
- **C++**: `private`, `protected`, `public` sections.

## Getters and setters vs direct access

- Getters/setters allow validation, lazy computation, logging and future change without breaking callers.
- Over-exposing setters that mutate freely defeats encapsulation - expose behavior ("transfer money") rather than raw fields ("set balance").
- Value objects can be immutable: set once in the constructor, no setters at all.

The behavior-over-fields rule is the senior answer: a `BankAccount` should expose `withdraw(amount)` (which can enforce the invariant), not `setBalance(x)` (which lets callers put it in any state). The same instinct — exposing behavior, not internals — shapes [low-level design](../system_design/low_level_design.md) answers.

## Common Interview Questions

- Why is encapsulation important? (state safety, maintainability, API stability)
- How is encapsulation achieved in Python? (conventions, properties, name mangling)
- Difference between encapsulation and abstraction - often asked together.
- Should every field have getters and setters? (no - expose behavior, not internals)
- Can encapsulation be bypassed? (reflection, `_x` access - yes, by design trade-off)

## Common mistakes beginners make

- Generating getters/setters for every field (that is ceremony, not encapsulation).
- Exposing mutable internal collections directly (return copies or read-only views).
- Confusing encapsulation (hide data/how) with abstraction (hide what/implementation) — the flagship pairing.
- Making everything public "for convenience" and then losing the ability to change internals.
- Letting objects be constructed in invalid states and relying on later checks.

## Quick revision summary

- Bundle state + behavior; hide internals; expose safe operations.
- Java enforces with modifiers; Python uses conventions + properties.
- Expose behavior ("withdraw"), not fields ("setBalance").
- Encapsulation hides how; abstraction hides what.

## Tips and Edge Cases

- Enforce invariants at the boundary: never let an object exist in an invalid state.
- Prefer immutable objects for value types; mutability should be a deliberate choice.
- In Python interviews, name the convention and the `property` decorator to show real-world knowledge.
- Contrast with abstraction: encapsulation hides *how* data is stored; abstraction hides *what* is done.
- Encapsulation is what makes [classes and objects](classes_objects.md) safe to reuse across a codebase.

## Further Reading

- [Encapsulation in Java - GeeksforGeeks](https://www.geeksforgeeks.org/encapsulation-in-java/) - Code examples.
- [Encapsulation (Computer Programming) - Wikipedia](https://en.wikipedia.org/wiki/Encapsulation_(computer_programming)) - Formal definition.
- [Python Properties - Real Python](https://realpython.com/python-property/) - Idiomatic encapsulation in Python.
- [Data Hiding - Wikipedia](https://en.wikipedia.org/wiki/Information_hiding) - The design principle behind it.

## Related Topics

- [classes_objects.md](classes_objects.md)
- [abstraction.md](abstraction.md)
- [inheritance.md](inheritance.md)
- [low_level_design.md](../system_design/low_level_design.md)
- [polymorphism.md](polymorphism.md)

*Generated by job-prep-cli on 2026-08-05.*
