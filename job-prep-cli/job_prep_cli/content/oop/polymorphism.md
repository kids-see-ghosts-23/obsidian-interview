# Polymorphism

Polymorphism ("many forms") lets one interface work with many implementations and is the mechanism behind the Strategy and Factory patterns. It is a guaranteed OOP interview topic at 15-20 LPA companies.

## Core concepts

Two kinds:

- **Compile-time (static) polymorphism**: method overloading and operator overloading - the compiler decides which method to call based on argument types at compile time.
- **Runtime (dynamic) polymorphism**: method overriding - the actual object type decides which method runs at runtime (via virtual dispatch).

```python
class Shape:
    def area(self):
        raise NotImplementedError

class Circle(Shape):
    def __init__(self, r):
        self.r = r
    def area(self):
        return 3.14159 * self.r * self.r

class Square(Shape):
    def __init__(self, side):
        self.side = side
    def area(self):
        return self.side * self.side

def print_area(shape):     # one function, many forms
    print(shape.area())
```

## Static vs dynamic binding

- **Static binding**: resolved at compile time using the declared type (overloading, private/static/final methods in Java).
- **Dynamic binding**: resolved at runtime using the actual object type (overridden methods in Java/C++/Python).
- Python is dynamically typed and everything is late-bound - overloads do not exist; the last definition wins.

## Virtual functions and dispatch

- In C++, methods are non-virtual by default; `virtual` enables dynamic dispatch through a vtable.
- In Java, instance methods are virtual by default (except final/private/static).
- In Python, all methods are virtual.
- Interfaces are the purest expression of polymorphism: code depends on the abstraction, implementations plug in.

## Duck typing

- "If it walks like a duck and quacks like a duck, it is a duck": Python cares about behavior, not declared type.
- `print_area` above works for any object exposing `area()` - no inheritance required.

## Common interview questions

- Runtime vs compile-time polymorphism - examples of each.
- What is dynamic method dispatch?
- How does Python achieve polymorphism without interfaces?
- Difference between overriding and overloading (see overloading_overriding.md).
- How is polymorphism used in design patterns? (Strategy, Factory, Template Method)

## Tips and edge cases

- When asked for an example, model real behavior (payments, shapes, notifications) - not abstract filler.
- In Java/C++, mention vtables/function pointers to show depth.
- State the benefit: polymorphism decouples callers from implementations, enabling open/closed extension.
- Watch out: Python's duck typing means a missing method fails at runtime, not compile time.

## Further Reading

- [Polymorphism in Java - GeeksforGeeks](https://www.geeksforgeeks.org/polymorphism-in-java/) - Static and dynamic with code.
- [Polymorphism (Computer Science) - Wikipedia](https://en.wikipedia.org/wiki/Polymorphism_(computer_science)) - Formal taxonomy.
- [Duck Typing - Wikipedia](https://en.wikipedia.org/wiki/Duck_typing) - Python's approach.
- [Virtual Function - Wikipedia](https://en.wikipedia.org/wiki/Virtual_function) - C++ dispatch under the hood.
