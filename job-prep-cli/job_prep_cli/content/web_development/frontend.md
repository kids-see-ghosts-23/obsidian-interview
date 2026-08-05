# Frontend Development

Frontend questions target full-stack and frontend roles in the 15-20 LPA range at Indian product companies. The bar: solid JavaScript fundamentals, a framework (React most often), state management, and browser fundamentals.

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

## React (the default choice)

- Components and props; state with `useState`; effects with `useEffect` (and dependency arrays).
- Hooks rules: top-level only, no conditionals.
- **Context API**: avoid prop drilling; **Redux Toolkit**: global state for complex apps (slices, actions, selectors, thunks/RTK Query).
- Re-rendering and optimization: keys in lists, `useMemo`, `useCallback`, `React.memo`.
- Virtual DOM and reconciliation - why keys matter.
- Angular (modules, DI, RxJS) and Vue (reactive refs, computed) - know the concepts, mention if asked.

## Common interview questions

- Explain closures, hoisting, and `this`.
- What is the event loop? How do microtasks and macrotasks differ?
- Promise vs async/await; how do you handle errors?
- What is the virtual DOM?
- Controlled vs uncontrolled components; why keys?
- How would you optimize a slow React list?

## Tips and edge cases

- Build one polished React app with hooks + context/redux, deployed - and be ready to discuss it.
- Practice 10 classic JS questions (debounce, throttle, deep clone, flatten array, promises) - they come up constantly.
- Accessibility and performance (lazy loading, code splitting, bundle size) signal seniority.
- When asked "how does a page load", walk DOM -> CSSOM -> render -> paint with async script behavior.

## Further Reading

- [MDN Web Docs - Learn](https://developer.mozilla.org/en-US/docs/Learn) - HTML, CSS and JS reference.
- [React Learn - react.dev](https://react.dev/learn) - The official React tutorial.
- [JavaScript - MDN](https://developer.mozilla.org/en-US/docs/Web/JavaScript) - Language reference.
- [JavaScript Info](https://javascript.info/) - The best free JS course with interview-style chapters.
