# Frameworks and Libraries

Interviewers for 15-20 LPA roles care less about which framework you use and more about why you chose it and how deeply you understand it. This note covers choosing frameworks, the ecosystem map, and testing tooling.

## How to choose a framework

Decision inputs: team skills, ecosystem maturity, performance needs, hiring pool in India, long-term maintenance, typing.

- **React**: biggest ecosystem, most job openings in India, huge community; needs more libraries for routing/state.
- **Angular**: batteries included (routing, forms, DI, RxJS), opinionated - common in enterprise and service-based companies.
- **Vue**: gentle learning curve, great docs, good for small-to-medium teams.
- **Next.js**: React + SSR/SSG - SEO and performance; increasingly the default for new React apps.
- Backend: Express (minimal), NestJS (structured), FastAPI (typed async Python), Django (batteries), Spring Boot (enterprise).

In interviews, state the trade-off: "I chose X because Y, at the cost of Z" - never "because it is popular".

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

## Common interview questions

- Why React over Angular (or vice versa)?
- What is the difference between a library and a framework? (You call a library; a framework calls you - inversion of control.)
- How do you structure a large React/Spring project?
- What does a good test suite look like?
- How do you keep dependencies secure and updated?

## Tips and edge cases

- Know the internals of your primary framework (reconciliation, hooks, DI container) - "I use it" is not enough at 15-20 LPA.
- Say "inversion of control" when defining a framework - it is the textbook distinction.
- Mention monorepos and versioning strategy only if relevant - keep answers focused.
- Show a testing pyramid awareness; interviewers ask "how would you test this feature?" often.

## Further Reading

- [React Documentation](https://react.dev/) - Hooks, rendering, ecosystem.
- [Angular Documentation](https://angular.dev/) - Modules, DI, RxJS.
- [Vue Guide](https://vuejs.org/guide/introduction.html) - Reactive fundamentals.
- [The Testing Pyramid - Martin Fowler](https://martinfowler.com/articles/practical-test-pyramid.html) - What to test at each level.
