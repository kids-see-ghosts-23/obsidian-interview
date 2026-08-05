# Overloading and Overriding

Overloading and overriding are the two ways methods get reused and specialized, and the overloading-vs-overriding question appears in almost every 15-20 LPA OOP round. Master the difference and the dispatch rules.

## Method overloading (compile-time polymorphism)

- Same method name, different parameter lists (count or types), same class.
- Decided at **compile time** by the argument types - static binding.
- Java and C++ support it; **Python does not** - the last definition wins (use default arguments or `*args`/`**kwargs` instead).

```java
class Calculator {
    int add(int a, int b) { return a + b; }
    int add(int a, int b, int c) { return a + b + c; }
    double add(double a, double b) { return a + b; }
}
```

## Method overriding (runtime polymorphism)

- Same signature in a subclass, redefining a parent method.
- Decided at **runtime** by the actual object type - dynamic binding / virtual dispatch.
- The subclass method must honor the parent contract (same signature, Java requires `@Override`, can widen access but not narrow it).
- Python: override by redefining; call the parent with `super().method()`.

```python
class Vehicle:
    def start(self):
        return "engine started"

class ElectricCar(Vehicle):
    def start(self):
        return super().start() + " silently"
```

## Static vs dynamic binding recap

| Aspect        | Overloading            | Overriding           |
| ------------- | ---------------------- | -------------------- |
| Where         | same class             | subclass vs parent   |
| Signatures    | different params       | identical signature  |
| Resolved      | compile time (static)  | runtime (dynamic)    |
| Purpose       | convenience, same op with different inputs | specialization of behavior |

## Rules and gotchas

- Overloaded methods are chosen by compile-time (declared) type; overriding by runtime type.
- Covariant return types (Java 5+): an override may return a subtype.
- Static methods can be hidden but not overridden (Java/C++).
- In Java, private/final/static methods bind statically even if "overridden" in a subclass.
- Python's `super()` is essential to avoid breaking the parent's initialization when overriding `__init__`.

## Common interview questions

- Difference between overloading and overriding - the classic.
- Can you overload by return type alone? (No - ambiguity.)
- Can you override a static method? (No - hiding only.)
- What is dynamic method dispatch?
- How does Python handle overloading? (It doesn't; default args.)

## Tips and edge cases

- Answer the flagship question with a table or clear example - structure earns credit.
- When overriding, always call `super().__init__()` (Python) or `super()` (Java) unless you have a reason not to.
- Use `@Override`/`@abstractmethod` annotations deliberately in interviews - it signals discipline.
- Say "overloading is static binding, overriding is dynamic binding" and explain what each means.

## Further Reading

- [Method Overloading in Java - GeeksforGeeks](https://www.geeksforgeeks.org/overloading-in-java/) - Rules and examples.
- [Method Overriding in Java - GeeksforGeeks](https://www.geeksforgeeks.org/overriding-in-java/) - Rules and super keyword.
- [Dynamic Dispatch - Wikipedia](https://en.wikipedia.org/wiki/Dynamic_dispatch) - How runtime binding works.
- [Python super() - Real Python](https://realpython.com/python-super/) - Cooperative inheritance in Python.
