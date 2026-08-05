# Polymorphism

## Table of Contents

- [Core concepts](#core-concepts)
- [Static vs dynamic binding](#static-vs-dynamic-binding)
- [Virtual functions and dispatch](#virtual-functions-and-dispatch)
- [Duck typing](#duck-typing)
- [Common Interview Questions](#common-interview-questions)
- [Common mistakes beginners make](#common-mistakes-beginners-make)
- [Quick revision summary](#quick-revision-summary)
- [Tips and Edge Cases](#tips-and-edge-cases)
- [Further Reading](#further-reading)


Polymorphism ("many forms") lets one interface work with many implementations and is the mechanism behind the Strategy and Factory patterns. It is a guaranteed OOP interview topic at 15-20 LPA companies. Think of a universal remote: one button labeled "play" makes the TV, the soundbar, and the game console each do their own thing — the interface is one, the behaviors are many.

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

`print_area` never needs to know whether it got a Circle or a Square — it calls `area()` and the runtime dispatches to the right implementation. That decoupling is the entire point of polymorphism, and it is why [inheritance](inheritance.md) exists: the subclass is substitutable for the parent, and callers depend on the parent type.

## Static vs dynamic binding

- **Static binding**: resolved at compile time using the declared type (overloading, private/static/final methods in Java).
- **Dynamic binding**: resolved at runtime using the actual object type (overridden methods in Java/C++/Python).
- Python is dynamically typed and everything is late-bound - overloads do not exist; the last definition wins.

## Virtual functions and dispatch

- In C++, methods are non-virtual by default; `virtual` enables dynamic dispatch through a vtable.
- In Java, instance methods are virtual by default (except final/private/static).
- In Python, all methods are virtual.
- Interfaces are the purest expression of polymorphism: code depends on the abstraction, implementations plug in — see [abstraction](abstraction.md).

The vtable (C++) / method table explanation is the depth signal: each object carries a pointer to a table of function pointers, so a virtual call is one extra indirection. Say "dynamic dispatch goes through the vtable" and you have out-answered most candidates.

## Duck typing

- "If it walks like a duck and quacks like a duck, it is a duck": Python cares about behavior, not declared type.
- `print_area` above works for any object exposing `area()` - no inheritance required.

## Common Interview Questions

- Runtime vs compile-time polymorphism - examples of each.
- What is dynamic method dispatch?
- How does Python achieve polymorphism without interfaces?
- Difference between overriding and overloading (see [overloading and overriding](overloading_overriding.md)).
- How is polymorphism used in design patterns? (Strategy, Factory, Template Method)

## Common mistakes beginners make

- Calling overloading "polymorphism" without distinguishing compile-time vs runtime.
- Claiming Python supports method overloading (it does not — last definition wins).
- Forgetting that polymorphism is the mechanism behind the Open/Closed principle.
- Thinking duck typing means no contracts exist (missing methods still fail at runtime).
- Not connecting polymorphism to [low-level design](../system_design/low_level_design.md) patterns like Strategy.

## Quick revision summary

- Compile-time = overloading (static binding); runtime = overriding (dynamic binding).
- Dynamic dispatch via vtable/method tables; Python is fully late-bound.
- Duck typing: behavior over declared type.
- One interface, many implementations = Open/Closed extension.

## Tips and Edge Cases

- When asked for an example, model real behavior (payments, shapes, notifications) - not abstract filler.
- In Java/C++, mention vtables/function pointers to show depth.
- State the benefit: polymorphism decouples callers from implementations, enabling open/closed extension.
- Watch out: Python's duck typing means a missing method fails at runtime, not compile time.
- Pair this with [encapsulation](encapsulation.md) and [abstraction](abstraction.md) — interviewers often ask how the four pillars work together.

## Further Reading

- [Polymorphism in Java - GeeksforGeeks](https://www.geeksforgeeks.org/polymorphism-in-java/) - Static and dynamic with code.
- [Polymorphism (Computer Science) - Wikipedia](https://en.wikipedia.org/wiki/Polymorphism_(computer_science)) - Formal taxonomy.
- [Duck Typing - Wikipedia](https://en.wikipedia.org/wiki/Duck_typing) - Python's approach.
- [Virtual Function - Wikipedia](https://en.wikipedia.org/wiki/Virtual_function) - C++ dispatch under the hood.

## Related Topics

- [inheritance.md](inheritance.md)
- [overloading_overriding.md](overloading_overriding.md)
- [abstraction.md](abstraction.md)
- [classes_objects.md](classes_objects.md)
- [low_level_design.md](../system_design/low_level_design.md)

*Generated by job-prep-cli on 2026-08-05.*
