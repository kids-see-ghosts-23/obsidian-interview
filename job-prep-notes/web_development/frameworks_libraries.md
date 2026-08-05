# Frameworks and Libraries

## Table of Contents

- [How to choose a framework](#how-to-choose-a-framework)
- [Frontend ecosystem map](#frontend-ecosystem-map)
- [Backend ecosystem map](#backend-ecosystem-map)
- [Testing types (know the pyramid)](#testing-types-know-the-pyramid)
- [Common Interview Questions](#common-interview-questions)
- [Common mistakes beginners make](#common-mistakes-beginners-make)
- [Quick revision summary](#quick-revision-summary)
- [Tips and Edge Cases](#tips-and-edge-cases)
- [Further Reading](#further-reading)


Interviewers for 15-20 LPA roles care less about which framework you use and more about why you chose it and how deeply you understand it. This note covers choosing frameworks, the ecosystem map, and testing tooling. The core distinction to nail: with a library you call it, with a framework it calls you — inversion of control.

## How to choose a framework

Decision inputs: team skills, ecosystem maturity, performance needs, hiring pool in India, long-term maintenance, typing.

- **React**: biggest ecosystem, most job openings in India, huge community; needs more libraries for routing/state.
- **Angular**: batteries included (routing, forms, DI, RxJS), opinionated - common in enterprise and service-based companies.
- **Vue**: gentle learning curve, great docs, good for small-to-medium teams.
- **Next.js**: React + SSR/SSG - SEO and performance; increasingly the default for new React apps.
- Backend: Express (minimal), NestJS (structured), FastAPI (typed async Python), Django (batteries), Spring Boot (enterprise).

In interviews, state the trade-off: "I chose X because Y, at the cost of Z" - never "because it is popular". The same "choice with a named trade-off" framing runs through [real-world tradeoffs](../system_design/real_world_tradeoffs.md).

## Frontend ecosystem map

- Build tooling: Vite (fast, modern), webpack (legacy but everywhere), esbuild, turbopack.
- State: Redux Toolkit, Zustand, Jotai, Context API.
- Data fetching: TanStack Query, SWR, RTK Query.
- Styling: Tailwind, CSS Modules, styled-components.
- Testing: Vitest/Jest, React Testing Library, Cypress/Playwright.

## Backend ecosystem map

- Validation: Zod (TS), Pydantic (Python), Jakarta Validation (Java).
- ORMs: Prisma, Sequelize, TypeORM (Node); SQLAlchemy/Django ORM (Python); Hibernate/JPA (Java).
- Queues: BullMQ (Node), Celery (Python), RabbitMQ/Kafka (infra).
- Testing: pytest, Jest/Vitest, JUnit.

## Testing types (know the pyramid)

- **Unit**: one function/class in isolation, mocked deps - fastest, most numerous.
- **Integration**: modules together with real DB/API - fewer, slower.
- **E2E**: full user flows in a browser (Playwright/Cypress) - fewest, slowest, highest confidence.
- Coverage is a proxy, not a goal: test behavior, not implementation.

The pyramid answer: many fast unit tests at the base, fewer integration tests in the middle, a handful of E2E at the top. When the interviewer asks "how would you test this feature?", map it onto the pyramid.

## Common Interview Questions

- Why React over Angular (or vice versa)?
- What is the difference between a library and a framework? (You call a library; a framework calls you - inversion of control.)
- How do you structure a large React/Spring project?
- What does a good test suite look like?
- How do you keep dependencies secure and updated?

## Common mistakes beginners make

- Choosing a framework "because everyone uses it" with no trade-off reasoning.
- Calling everything a "framework" without knowing inversion of control.
- Testing implementation details (spies on internal functions) instead of behavior.
- Ignoring the build tooling story (bundling, code splitting, tree shaking).
- Chasing the newest library instead of mastering the primary stack's internals.

## Quick revision summary

- Library: you call it. Framework: it calls you (inversion of control).
- React (ecosystem), Angular (batteries), Vue (gentle), Next.js (SSR/SSG).
- Test pyramid: many unit, some integration, few E2E — test behavior, not internals.
- Justify every choice with a named trade-off.

## Tips and Edge Cases

- Know the internals of your primary framework (reconciliation, hooks, DI container) - "I use it" is not enough at 15-20 LPA.
- Say "inversion of control" when defining a framework - it is the textbook distinction.
- Mention monorepos and versioning strategy only if relevant - keep answers focused.
- Show a testing pyramid awareness; interviewers ask "how would you test this feature?" often.
- Framework depth pairs with the [frontend](frontend.md) and [backend](backend.md) fundamentals notes.

## Further Reading

- [React Documentation](https://react.dev/) - Hooks, rendering, ecosystem.
- [Angular Documentation](https://angular.dev/) - Modules, DI, RxJS.
- [Vue Guide](https://vuejs.org/guide/introduction.html) - Reactive fundamentals.
- [The Testing Pyramid - Martin Fowler](https://martinfowler.com/articles/practical-test-pyramid.html) - What to test at each level.

## Related Topics

- [frontend.md](frontend.md)
- [backend.md](backend.md)
- [authentication_authorization.md](authentication_authorization.md)

*Generated by job-prep-cli on 2026-08-05.*
