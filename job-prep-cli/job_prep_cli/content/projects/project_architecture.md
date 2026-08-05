# Project Architecture

How you structure a project is what interviewers inspect when they grill your resume. This note covers the layering, module boundaries, API design and data modeling decisions that make a project defensible at 15-20 LPA interviews.

## Layering and separation of concerns

- **Presentation**: HTTP layer - routes, request parsing, validation, response shaping.
- **Application/Service**: use cases and business rules - the "what the app does".
- **Domain**: core business entities and invariants.
- **Infrastructure**: database, cache, queues, external APIs.

This separation makes each piece testable and swapable - the argument to make in interviews.

```
project/
├── src/
│   ├── api/            # routes, middleware, DTOs
│   ├── services/       # business logic
│   ├── repositories/   # data access
│   ├── models/         # entities/schemas
│   └── config/         # env config, dependency wiring
├── tests/
├── Dockerfile
└── README.md
```

## API design for projects

- REST with clear resources (`/api/orders/{id}`), consistent errors `{error: {code, message}}`, pagination on lists.
- Validation at the boundary (Zod/Pydantic) - never trust the client.
- Versioning (`/api/v1`) if you plan evolution.
- See api_design.md for the full checklist.

## Database schema design

- Normalize to 3NF for the core (see normalization.md), denormalize hot read paths.
- Choose the primary key deliberately (UUID vs auto-increment - UUID for distributed, int for speed).
- Index the columns used in `WHERE`/`JOIN`/`ORDER BY`; composite indexes follow the leftmost-prefix rule.
- Represent status with enums/check constraints; use timestamps (`created_at`, `updated_at`).
- Money as integers (paise/cents) - never floats.

## Making it production-like

- Config via environment variables with sensible defaults and a `.env.example`.
- Structured logging; correlation ids for request tracing.
- Health endpoint (`/healthz`) for load balancers.
- Background jobs via queues for slow work (email, image processing, reports).
- Graceful shutdown and retry-with-backoff for external calls.

## Common interview questions

- How is your project organized and why?
- How would you test this service in isolation? (Dependency injection + fakes)
- What happens to your queue if the worker crashes?
- How do you keep secrets out of the codebase?
- Where would you add caching in this project?

## Tips and edge cases

- Be ready to draw the architecture diagram and the DB schema on the whiteboard.
- Every layer decision needs a "why" - layering for testability, repository pattern for DB swaps.
- Mention the module you are proudest of and its design constraints.
- Honest gaps are fine: "the search is naive, I would move it to Elasticsearch" shows judgment.

## Further Reading

- [The Twelve-Factor App](https://12factor.net/) - The production checklist for app architecture.
- [Clean Architecture - Martin Fowler](https://martinfowler.com/articles/microservices.html) - Context for layering decisions.
- [Layered Architecture - Microsoft](https://learn.microsoft.com/en-us/dotnet/architecture/modern-web-apps-azure/common-web-application-architectures) - Layer responsibilities.
- [PostgreSQL Indexing Guide](https://use-the-index-luke.com/) - Practical index design.
