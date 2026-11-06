# C and C++ Interview Questions (Language-Specific)

## C Interview Questions

### Basics & Compilation
1. **What are the stages of compilation in C?**  
   - *Answer hint:* Preprocessing (`#include`, `#define`, macro expansion) → Compilation (to assembly) → Assembly (to object code `.o`) → Linking (resolves symbols, produces executable).

2. **What’s the difference between `#include <file.h>` and `#include "file.h"`?**  
   - `< >` searches system/include paths; `" "` searches the current directory first, then system paths.

3. **What does the `static` keyword do in C?** (two contexts)  
   - *At file scope:* limits symbol visibility to the translation unit (internal linkage).  
   - *Inside a function:* variable retains its value across calls and has static storage duration.

4. **Difference between declaration and definition?**  
   - Declaration introduces name/type (`extern int x;`, function prototype). Definition allocates storage or provides the body (`int x = 5;`).

5. **What is `extern` used for?**  
   - Declares a variable/function defined in another translation unit; tells the compiler the symbol exists elsewhere.

### Pointers & Memory
6. **What’s the difference between `malloc`, `calloc`, `realloc`, and `free`?**  
   - `malloc(size)`: allocates uninitialized memory.  
   - `calloc(n, size)`: allocates zero-initialized memory for `n` elements.  
   - `realloc(ptr, new_size)`: resizes allocation (may move).  
   - `free(ptr)`: releases memory.

7. **What is a dangling pointer? How do you avoid it?**  
   - Pointer to memory that has been freed or gone out of scope. Avoid by setting to `NULL` after `free`, not returning addresses of local variables, and careful ownership.

8. **Difference between `const int *p`, `int * const p`, and `const int * const p`?**  
   - `const int *p`: pointer to const int (can’t change `*p`).  
   - `int * const p`: const pointer to int (can’t change `p`).  
   - `const int * const p`: neither can change.

9. **What is a `void *` pointer?**  
   - Generic pointer that can hold any data pointer type; must be cast (required in C++, implicit in C) before dereferencing. Cannot do pointer arithmetic portably without casting.

10. **What happens if you `free()` the same pointer twice?**  
    - Undefined behavior (often heap corruption/crash). Note: `free(NULL)` is safe (no-op).

11. **Difference between stack and heap allocation?**  
    - Stack: automatic, fast, limited size, freed when scope ends.  
    - Heap: manual (`malloc`/`free`), flexible size, persists until freed, slower, risk of leaks.

12. **What is pointer arithmetic?**  
    - Adding `n` to a `T*` advances by `n * sizeof(T)` bytes. Valid mainly within the same array (or one past the end).

### Arrays, Strings & Types
13. **Difference between `char str[] = "hello"` and `char *str = "hello"`?**  
    - Array: modifiable copy in writable storage.  
    - Pointer to string literal: points to read-only memory; modifying is undefined behavior.

14. **What does `sizeof` return? Why can’t it give array length from a pointer parameter?**  
    - `sizeof` gives size in bytes at compile time (for types/arrays in scope). Arrays decay to pointers when passed to functions, so `sizeof(param)` becomes pointer size.

15. **What is the difference between `struct` and `union`?**  
    - `struct`: members have separate storage; size ≥ sum (plus padding).  
    - `union`: members share the same memory; size = largest member. Useful for memory-saving variants/type-punning (careful with the active member).

16. **What is padding/alignment in structs? How can you control it?**  
    - Compiler inserts padding for alignment requirements. Control with member ordering, `#pragma pack` (non-standard/portability concerns), or compiler attributes; use `offsetof` to inspect.

17. **What is a function pointer? Give a use case.**  
    - Pointer storing a function’s address: `int (*cmp)(int, int);`. Use cases: callbacks, `qsort` comparator, dispatch tables/state machines.

### Preprocessor & Misc
18. **Difference between macros and inline functions (C99 `inline`)?**  
    - Macros: text substitution, no type checking, can cause multiple evaluation (e.g., `SQUARE(x++)`).  
    - Inline: type-checked, suggests inlining (not guaranteed), better debugging.

19. **What is undefined behavior, unspecified behavior, and implementation-defined behavior?**  
    - *Undefined behavior (UB):* standard imposes no requirements (e.g., out-of-bounds access) — anything can happen.  
    - *Unspecified behavior:* multiple valid outcomes, compiler needn’t document (e.g., order of some evaluations).  
    - *Implementation-defined behavior:* compiler documents behavior (e.g., size of `int`).

20. **What is `volatile`?**  
    - Tells compiler the value may change outside program control (hardware register, signal handler, shared memory in some contexts) — prevents certain optimizations/caching in registers. Not a thread-synchronization primitive.

---

## C++ Interview Questions

### OOP & Core C++
1. **What are the main differences between C and C++?**  
   - C++ adds classes/OOP, templates, exceptions, namespaces, function/operator overloading, references, RAII, stronger type system features, STL, etc., while remaining largely C-compatible.

2. **Explain the four pillars of OOP in C++.**  
   - *Encapsulation:* bundle data + methods, control access.  
   - *Abstraction:* expose essential interface.  
   - *Inheritance:* derive new classes.  
   - *Polymorphism:* same interface, different behavior (compile-time via overload/templates, runtime via virtual functions).

3. **What is the difference between `class` and `struct` in C++?**  
   - Default access: `class` members are `private`, `struct` members are `public`. Default inheritance has the same difference. Otherwise functionally equivalent.

4. **What are constructors and destructors? What’s a virtual destructor and when do you need it?**  
   - Constructor initializes; destructor cleans up. If a class is used polymorphically (deleted via base pointer), the base destructor must be `virtual` to ensure derived cleanup; otherwise undefined behavior/resource leak.

5. **What is the Rule of 0/3/5?**  
   - *Rule of 3 (pre-C++11):* if you define destructor, copy constructor, or copy assignment, define all three.  
   - *Rule of 5 (C++11+):* add move constructor and move assignment.  
   - *Rule of 0:* prefer managing resources via RAII members (`std::vector`, `std::unique_ptr`) so you don’t define special members.

6. **Difference between copy constructor and copy assignment operator?**  
   - Copy constructor creates a new object from an existing one. Copy assignment replaces contents of an already-initialized object; must handle self-assignment and release old resources.

7. **What is the `this` pointer?**  
   - Implicit pointer to the current object in non-static member functions; type `ClassName*` (or `const ClassName*` in const methods).

### Polymorphism & Virtuals
8. **How does runtime polymorphism work in C++? What is a vtable?**  
   - Classes with `virtual` functions typically have a vptr pointing to a vtable (table of function pointers). Calls through base pointer/reference dispatch to the correct override at runtime.

9. **What is a pure virtual function and an abstract class?**  
   - `virtual void f() = 0;` makes a function pure virtual. A class with at least one pure virtual function is abstract and cannot be instantiated (unless all pure virtuals are implemented in a derived class).

10. **Can constructors be virtual? Can destructors?**  
    - Constructors: no (object type/vtable not fully set up).  
    - Destructors: yes, and should be virtual in polymorphic base classes.

11. **What is function overloading vs overriding vs hiding?**  
    - *Overloading:* same name, different parameter lists in the same scope (compile-time).  
    - *Overriding:* derived class redefines a base `virtual` function with the same signature.  
    - *Hiding:* a derived name hides base names (e.g., different signature or non-virtual context); `using Base::func;` can expose them.

### Memory & RAII
12. **What is RAII?**  
    - *Resource Acquisition Is Initialization:* tie resource lifetime to object lifetime. Acquire in constructor, release in destructor (e.g., smart pointers, locks, file handles). Ensures cleanup on scope exit, including exceptions.

13. **Difference between `new/delete` and `malloc/free`?**  
    - `new/delete`: type-aware, calls constructors/destructors, throws `std::bad_alloc` on failure (by default), can be overloaded.  
    - `malloc/free`: raw memory, no constructor/destructor calls, returns `NULL` on failure, C-style.

14. **Explain `unique_ptr`, `shared_ptr`, and `weak_ptr`.**  
    - `unique_ptr`: sole ownership, non-copyable, movable, low-overhead RAII.  
    - `shared_ptr`: shared ownership via reference count; deletes when count reaches 0.  
    - `weak_ptr`: non-owning observer of `shared_ptr` to break cycles; use `lock()` to access.

15. **What is a memory leak? How do smart pointers help?**  
    - Allocated memory never freed/unreachable. Smart pointers automatically release owned resources, reducing leaks (still possible with `shared_ptr` reference cycles).

### Modern C++ (C++11 and beyond)
16. **What are lvalues and rvalues? What are rvalue references (`T&&`)?**  
    - Lvalue: has identity/addressable. Rvalue: temporary/expiring value. `T&&` binds to rvalues, enabling move semantics and perfect forwarding.

17. **What is move semantics? What does `std::move` actually do?**  
    - Move transfers resources from a temporary/source object instead of copying. `std::move` doesn’t move — it casts to an rvalue reference, enabling move constructor/assignment to be selected.

18. **What is perfect forwarding?**  
    - Preserving value category (lvalue/rvalue) when passing arguments through a wrapper/template using forwarding references (`T&&` in a deduced context) and `std::forward<T>(arg)`.

19. **What are `auto`, `decltype`, and range-based `for`?**  
    - `auto`: type deduction from initializer.  
    - `decltype(expr)`: yields type of expression.  
    - Range-based `for`: iterates over containers/ranges (`for (auto& x : v)`).

20. **What is a lambda expression? What are capture modes?**  
    - Anonymous function object: `[captures](params){ body }`.  
    - Captures: `[]` none, `[=]` by value, `[&]` by reference, `[x,&y]` specific, `[this]`/`[*this]` object. `mutable` allows modifying by-value captures.

21. **What does `constexpr` mean?**  
    - Indicates a value/function can be evaluated at compile time (when given constant inputs). Enables compile-time computation, template arguments, and optimizations (capabilities expanded in later C++ standards).

22. **What are `nullptr` vs `NULL` vs `0`?**  
    - `nullptr` (C++11) is a `std::nullptr_t` prvalue; type-safe, avoids overload ambiguity between pointer and integer. `NULL`/`0` are integer literals in many contexts.

### Templates, STL & Misc
23. **What are templates? Difference between function and class templates?**  
    - Compile-time generic programming. Function templates deduce types from arguments; class templates usually require explicit type arguments (CTAD in C++17 helps). Instantiated per type used.

24. **What is template specialization?**  
    - Providing a custom implementation for specific template arguments (full or partial specialization for class templates).

25. **Difference between `std::vector`, `std::list`, and `std::map` (high level)?**  
    - `vector`: contiguous dynamic array, fast random access/push_back, insert/erase in middle costly.  
    - `list`: doubly linked, stable iterators, fast splice/insert/erase given iterator, no random access.  
    - `map`: ordered key-value (usually red-black tree), `O(log n)` lookup/insert, keys sorted.

26. **What is iterator invalidation?**  
    - Operations that make existing iterators/pointers/references invalid (e.g., `vector` reallocation may invalidate all; `unordered_map` rehash may invalidate iterators).

27. **What is the difference between `throw`, `try/catch`, and `noexcept`?**  
    - `throw` raises an exception; `try/catch` handles it. `noexcept` specifies a function won’t throw (or conditionally); if it does throw, `std::terminate` is called. Important for move operations/optimizations.

28. **What is a namespace? Why avoid `using namespace std;` in headers?**  
    - Namespace prevents name collisions. `using namespace std;` in headers pollutes every includer’s namespace and can cause ambiguous collisions.

29. **What are references vs pointers in C++?**  
    - Reference: alias, must be initialized, cannot be reseated, no null reference (in valid code), cleaner syntax.  
    - Pointer: can be null, reseatable, supports arithmetic, explicit dereference.

30. **What is `explicit` used for?**  
    - Prevents implicit conversions/copy-initialization via single-argument (or convertible) constructors and conversion operators. Helps avoid surprising conversions (e.g., `MyClass obj = 5;`).
