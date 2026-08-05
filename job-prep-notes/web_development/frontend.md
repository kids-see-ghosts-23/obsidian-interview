# Frontend Development

## Table of Contents

- [HTML, CSS and the DOM](#html-css-and-the-dom)
- [JavaScript ES6+ fundamentals](#javascript-es6-fundamentals)
- [React (the default choice)](#react-the-default-choice)
- [Common Interview Questions](#common-interview-questions)
- [Common mistakes beginners make](#common-mistakes-beginners-make)
- [Quick revision summary](#quick-revision-summary)
- [Tips and Edge Cases](#tips-and-edge-cases)
- [Further Reading](#further-reading)


Frontend questions target full-stack and frontend roles in the 15-20 LPA range at Indian product companies. The bar: solid JavaScript fundamentals, a framework (React most often), state management, and browser fundamentals. Think of the frontend as the restaurant's dining room: HTML is the layout of the room, CSS is the decoration, JavaScript is the waiters reacting to customers, and React is a management system that only re-decorates the tables that actually changed.

## HTML, CSS and the DOM

- **HTML5**: semantic tags (header, main, section, article), forms and validation, accessibility basics (aria, alt text).
- **CSS**: box model, flexbox vs grid, specificity, pseudo-classes, responsive design (media queries), CSS variables, animation/transition.
- **DOM**: the tree the browser builds from HTML; DOM manipulation vs re-rendering; `document.getElementById`, event delegation (bubbling/capturing).
- Rendering pipeline: parse HTML -> build DOM/CSSOM -> render tree -> layout -> paint -> composite.

## JavaScript ES6+ fundamentals

- `let`/`const` vs `var` (block scope, hoisting, TDZ).
- Arrow functions and lexical `this`; closures; callbacks.
- **Async**: promises, `async/await`, `fetch`, microtasks vs macrotasks, the event loop.
- Array methods: map/filter/reduce; spread/rest; destructuring; optional chaining.

```javascript
const fetchUser = async (id) => {
  const res = await fetch(`/api/users/${id}`);
  if (!res.ok) throw new Error("failed");
  return res.json();
};
```

- **Event loop**: call stack, callback queue, microtask queue (promises run before macrotasks like setTimeout) - a favorite interview question.

The event loop is the single most-asked JS question: the call stack runs one thing at a time; async callbacks go to queues; microtasks (promise `.then`) always beat macrotasks (setTimeout, DOM events). Say "microtasks drain before macrotasks" and demonstrate with a `console.log` ordering example.

## React (the default choice)

- Components and props; state with `useState`; effects with `useEffect` (and dependency arrays).
- Hooks rules: top-level only, no conditionals.
- **Context API**: avoid prop drilling; **Redux Toolkit**: global state for complex apps (slices, actions, selectors, thunks/RTK Query).
- Re-rendering and optimization: keys in lists, `useMemo`, `useCallback`, `React.memo`.
- Virtual DOM and reconciliation - why keys matter.
- Angular (modules, DI, RxJS) and Vue (reactive refs, computed) - know the concepts, mention if asked.

The keys question is a favourite: keys let React match elements between renders; missing or index-based keys cause wrong state reuse during reordering. The full framework-selection picture is in [frameworks and libraries](frameworks_libraries.md).

## Common Interview Questions

- Explain closures, hoisting, and `this`.
- What is the event loop? How do microtasks and macrotasks differ?
- Promise vs async/await; how do you handle errors?
- What is the virtual DOM?
- Controlled vs uncontrolled components; why keys?
- How would you optimize a slow React list?
- Debounce vs throttle - implement and explain (a classic JS drill).

## Common mistakes beginners make

- Confusing `==` with `===`, and not knowing why `0 == "0"` is true but `0 === "0"` is false.
- Assuming `this` is the object that called the function (arrows capture it lexically).
- Mutating state directly in React (must use the setter).
- Putting non-serializable or heavy computation in `useEffect` dependencies.
- Blocking the main thread with synchronous work (long loops, big renders).

## Quick revision summary

- DOM/CSSOM -> render tree -> layout -> paint; event delegation via bubbling.
- Closures capture scope; `let/const` beat `var`; arrows fix `this`.
- Event loop: call stack + microtasks (promises) + macrotasks (timers).
- React: props/state/effects; keys for reconciliation; Context/Redux for global state.
- Server interaction and auth flows come from the [backend](backend.md) and [authentication](authentication_authorization.md) notes.

## Tips and Edge Cases

- Build one polished React app with hooks + context/redux, deployed - and be ready to discuss it.
- Practice 10 classic JS questions (debounce, throttle, deep clone, flatten array, promises) - they come up constantly.
- Accessibility and performance (lazy loading, code splitting, bundle size) signal seniority.
- When asked "how does a page load", walk DOM -> CSSOM -> render -> paint with async script behavior.
- Your frontend skills become resume evidence via [project ideas](../projects/project_ideas.md).

## Further Reading

- [MDN Web Docs - Learn](https://developer.mozilla.org/en-US/docs/Learn) - HTML, CSS and JS reference.
- [React Learn - react.dev](https://react.dev/learn) - The official React tutorial.
- [JavaScript - MDN](https://developer.mozilla.org/en-US/docs/Web/JavaScript) - Language reference.
- [JavaScript Info](https://javascript.info/) - The best free JS course with interview-style chapters.

## Related Topics

- [backend.md](backend.md)
- [frameworks_libraries.md](frameworks_libraries.md)
- [authentication_authorization.md](authentication_authorization.md)
- [project_ideas.md](../projects/project_ideas.md)

*Generated by job-prep-cli on 2026-08-05.*
