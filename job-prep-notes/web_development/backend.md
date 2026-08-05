# Backend Development

## Table of Contents

- [Core backend responsibilities](#core-backend-responsibilities)
- [The stacks (pick one deep, know the rest)](#the-stacks-pick-one-deep-know-the-rest)
- [REST vs GraphQL vs WebSockets](#rest-vs-graphql-vs-websockets)
- [Sessions, cookies and tokens](#sessions-cookies-and-tokens)
- [Server architecture patterns](#server-architecture-patterns)
- [Common Interview Questions](#common-interview-questions)
- [Common mistakes beginners make](#common-mistakes-beginners-make)
- [Quick revision summary](#quick-revision-summary)
- [Tips and Edge Cases](#tips-and-edge-cases)
- [Further Reading](#further-reading)


Backend interviews for 15-20 LPA roles test REST/GraphQL, authentication, databases, and how servers handle concurrency. Expect the "design an API" question plus framework-specific depth in your primary stack. Think of the backend as the restaurant kitchen: it receives orders (requests), checks the tickets (validation/auth), cooks from the pantry (database), and sends out dishes (responses) — and it must keep working when a hundred orders arrive at once.

## Core backend responsibilities

- Parse and validate requests; route to handlers; enforce auth; call services/database; return structured responses; handle errors and logging.
- Statelessness: keep session state out of the server process (Redis/JWT) so servers scale horizontally.
- Middleware: the pipeline wrapping every request (auth, logging, rate limiting, CORS, body parsing).

Statelessness is the senior answer: if sessions live in the process, adding a second server breaks logins. Put state in Redis or a token — the same horizontal-scaling logic as [scalability](../system_design/scalability.md).

## The stacks (pick one deep, know the rest)

- **Node.js/Express** (or Fastify/NestJS): event loop, non-blocking IO, `async/await`; great for IO-heavy APIs. NestJS adds structure (modules, DI, guards).
- **Python/Django** (or FastAPI/Flask): Django batteries-included (ORM, admin, auth); FastAPI for typed, async APIs.
- **Java/Spring Boot**: mature ecosystem, annotations, autoconfiguration; dominant in enterprise and fintech - high-paying 15-20 LPA roles often require it.

```javascript
// Express-style route with validation and async error handling
app.post("/api/orders", authMiddleware, async (req, res) => {
  const order = await ordersService.create(req.user.id, req.body);
  res.status(201).json(order);
});
```

## REST vs GraphQL vs WebSockets

- **REST**: resource URLs + methods + status codes; cacheable; see [API design](../system_design/api_design.md).
- **GraphQL**: one endpoint, client-defined shapes; good for mobile apps with variable network conditions.
- **WebSockets**: persistent full-duplex channel after an HTTP upgrade - chat, live updates, games.
- SSE (server-sent events) for one-way server push (notifications, live scores).

## Sessions, cookies and tokens

- **Cookie + session**: session id in a cookie, data on the server (or Redis). Simple revocation.
- **JWT**: stateless token with signature; client holds it; no server lookup - but revocation is hard and tokens must be short-lived.
- See [authentication and authorization](authentication_authorization.md) for the full picture (OAuth, SSO, RBAC).

## Server architecture patterns

- Layered: controllers -> services -> repositories.
- Clean architecture / dependency injection for testability.
- Caching (Redis), queues (BullMQ, Celery, Kafka) for background work (emails, images, reports).
- Rate limiting, retries with backoff, circuit breakers for third-party calls.
- Observability: structured logs, metrics (Prometheus), tracing.

The queue instinct is important: emails and reports should never run inline in a request — enqueue them. The same reasoning appears in [real-world tradeoffs](../system_design/real_world_tradeoffs.md) (sync vs async).

## Common Interview Questions

- Design a REST API for X (orders, tweets, bookings).
- How does Node.js handle thousands of concurrent connections? (Event loop, non-blocking IO - not threads)
- Cookie vs token authentication - pros and cons.
- How do you prevent SQL injection and XSS?
- How would you make an API idempotent?
- What is middleware and where do you use it?

## Common mistakes beginners make

- Blocking the event loop in Node (sync file/DB calls) — the classic Node failure.
- No input validation, then wondering why the API breaks on bad data.
- Storing secrets in code instead of environment variables.
- Skipping pagination and rate limiting on public endpoints.
- Writing raw SQL with string interpolation (SQL injection) instead of parameterized queries.

## Quick revision summary

- Request -> middleware pipeline -> validation -> service -> DB -> structured response.
- Stateless servers + Redis/JWT for state = horizontal scale.
- REST for CRUD/caching; GraphQL for client-shaped data; WebSockets for realtime.
- Background work belongs in queues; retries with backoff for third parties.
- Security basics: parameterized queries, HTTPS, env vars, rate limits.

## Tips and Edge Cases

- Have one stack you can write production-quality code in instantly; interviewers probe depth there.
- Always discuss: validation, auth, errors, logging, and how the endpoint scales.
- Mention idempotency for writes, pagination for lists, and rate limiting - the senior checklist.
- Security basics in every answer: input validation, parameterized queries, HTTPS, secrets in env vars.
- Backend conventions feed straight into [project architecture](../projects/project_architecture.md) and [deploying projects](../projects/deploying_projects.md).

## Further Reading

- [Node.js Learn - nodejs.org](https://nodejs.org/en/learn) - Official tutorials.
- [Django Documentation](https://docs.djangoproject.com/en/stable/) - Models, views, auth.
- [Spring Guides](https://spring.io/guides) - Getting started with Spring Boot.
- [REST API Design - Microsoft](https://learn.microsoft.com/en-us/azure/architecture/best-practices/api-design) - Conventions that interviewers expect.

## Related Topics

- [frontend.md](frontend.md)
- [authentication_authorization.md](authentication_authorization.md)
- [api_design.md](../system_design/api_design.md)
- [frameworks_libraries.md](frameworks_libraries.md)
- [computer_networks.md](../core_cs/computer_networks.md)

*Generated by job-prep-cli on 2026-08-05.*
