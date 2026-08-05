# Encapsulation

Encapsulation - bundling data with the methods that operate on it, and hiding internal state - is the OOP principle that most directly connects to writing production-safe code. Expect at least one question about it in 15-20 LPA interviews.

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

## Access modifiers by language

- **Java**: `private` (class only), `protected` (package + subclasses), `public` (everyone), package-private (default). Enforced by the compiler.
- **Python**: conventions only - `_x` (protected, don't touch), `__x` (name-mangled to `_Class__x`). Nothing is truly private; encapsulation is by convention and `property` is the idiomatic gate.
- **C++**: `private`, `protected`, `public` sections.

## Getters and setters vs direct access

- Getters/setters allow validation, lazy computation, logging and future change without breaking callers.
- Over-exposing setters that mutate freely defeats encapsulation - expose behavior ("transfer money") rather than raw fields ("set balance").
- Value objects can be immutable: set once in the constructor, no setters at all.

## Common interview questions

- Why is encapsulation important? (state safety, maintainability, API stability)
- How is encapsulation achieved in Python? (conventions, properties, name mangling)
- Difference between encapsulation and abstraction - often asked together.
- Should every field have getters and setters? (no - expose behavior, not internals)
- Can encapsulation be bypassed? (reflection, `_x` access - yes, by design trade-off)

## Tips and edge cases

- Enforce invariants at the boundary: never let an object exist in an invalid state.
- Prefer immutable objects for value types; mutability should be a deliberate choice.
- In Python interviews, name the convention and the `property` decorator to show real-world knowledge.
- Contrast with abstraction: encapsulation hides *how* data is stored; abstraction hides *what* is done.

## Further Reading

- [Encapsulation in Java - GeeksforGeeks](https://www.geeksforgeeks.org/encapsulation-in-java/) - Code examples.
- [Encapsulation (Computer Programming) - Wikipedia](https://en.wikipedia.org/wiki/Encapsulation_(computer_programming)) - Formal definition.
- [Python Properties - Real Python](https://realpython.com/python-property/) - Idiomatic encapsulation in Python.
- [Data Hiding - Wikipedia](https://en.wikipedia.org/wiki/Information_hiding) - The design principle behind it.
