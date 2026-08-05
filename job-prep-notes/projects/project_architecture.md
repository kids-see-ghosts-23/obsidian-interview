# Project Architecture

## Table of Contents

- [Layering and separation of concerns](#layering-and-separation-of-concerns)
- [API design for projects](#api-design-for-projects)
- [Database schema design](#database-schema-design)
- [Making it production-like](#making-it-production-like)
- [Common Interview Questions](#common-interview-questions)
- [Common mistakes beginners make](#common-mistakes-beginners-make)
- [Quick revision summary](#quick-revision-summary)
- [Tips and Edge Cases](#tips-and-edge-cases)
- [Further Reading](#further-reading)


How you structure a project is what interviewers inspect when they grill your resume. This note covers the layering, module boundaries, API design and data modeling decisions that make a project defensible at 15-20 LPA interviews. Think of a well-run restaurant kitchen: prep (infrastructure), line cooks (services), and the head chef (presentation layer) each have clear jobs — and no one reaches into another station's fridge without a ticket.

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

The reason this structure survives the interview: you can point at any folder and say what it is for, where it would change, and how to test it in isolation. That is the same thinking as [low-level design](../system_design/low_level_design.md) — SOLID applied at project scale.

## API design for projects

- REST with clear resources (`/api/orders/{id}`), consistent errors `{error: {code, message}}`, pagination on lists.
- Validation at the boundary (Zod/Pydantic) - never trust the client.
- Versioning (`/api/v1`) if you plan evolution.
- See [api_design](../system_design/api_design.md) for the full checklist.

## Database schema design

- Normalize to 3NF for the core (see [normalization](../databases_sql/normalization.md)), denormalize hot read paths.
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

The background-jobs instinct is the senior tell: anything slow or failure-prone (emails, image resizing, notifications) goes on a queue, not in the request path. The sync-vs-async reasoning is in [real-world tradeoffs](../system_design/real_world_tradeoffs.md).

## Common Interview Questions

- How is your project organized and why?
- How would you test this service in isolation? (Dependency injection + fakes)
- What happens to your queue if the worker crashes?
- How do you keep secrets out of the codebase?
- Where would you add caching in this project?

## Common mistakes beginners make

- One giant file/module doing everything (no separation — violates single responsibility).
- Business logic leaking into controllers or routes.
- No validation at the boundary, so bad data flows into the DB.
- Floats for money, magic numbers for statuses.
- Secrets committed to the repo because "it is private anyway".

## Quick revision summary

- Layers: presentation -> service -> domain -> infrastructure; testable and swappable.
- API: clean resources, structured errors, validation at the boundary, pagination.
- DB: 3NF core, deliberate keys, indexes on query columns, money as integers.
- Production-like: env config, structured logs, health endpoint, queues for slow work.

## Tips and Edge Cases

- Be ready to draw the architecture diagram and the DB schema on the whiteboard.
- Every layer decision needs a "why" - layering for testability, repository pattern for DB swaps.
- Mention the module you are proudest of and its design constraints.
- Honest gaps are fine: "the search is naive, I would move it to Elasticsearch" shows judgment.
- The same layering instincts apply when you build for the resume — start from [project ideas](project_ideas.md).

## Further Reading

- [The Twelve-Factor App](https://12factor.net/) - The production checklist for app architecture.
- [Clean Architecture - Martin Fowler](https://martinfowler.com/articles/microservices.html) - Context for layering decisions.
- [Layered Architecture - Microsoft](https://learn.microsoft.com/en-us/dotnet/architecture/modern-web-apps-azure/common-web-application-architectures) - Layer responsibilities.
- [PostgreSQL Indexing Guide](https://use-the-index-luke.com/) - Practical index design.

## Related Topics

- [project_ideas.md](project_ideas.md)
- [deploying_projects.md](deploying_projects.md)
- [high_level_design.md](../system_design/high_level_design.md)
- [low_level_design.md](../system_design/low_level_design.md)
- [portfolio_tips.md](../resume_interview/portfolio_tips.md)
- [real_world_tradeoffs.md](../system_design/real_world_tradeoffs.md)
- [git.md](../version_control/git.md)
- [backend.md](../web_development/backend.md)

*Generated by job-prep-cli on 2026-08-05.*
