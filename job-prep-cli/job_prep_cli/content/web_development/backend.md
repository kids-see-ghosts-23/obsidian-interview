# Backend Development

Backend interviews for 15-20 LPA roles test REST/GraphQL, authentication, databases, and how servers handle concurrency. Expect the "design an API" question plus framework-specific depth in your primary stack.

## Core backend responsibilities

- Parse and validate requests; route to handlers; enforce auth; call services/database; return structured responses; handle errors and logging.
- Statelessness: keep session state out of the server process (Redis/JWT) so servers scale horizontally.
- Middleware: the pipeline wrapping every request (auth, logging, rate limiting, CORS, body parsing).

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

- **REST**: resource URLs + methods + status codes; cacheable; see api_design.md.
- **GraphQL**: one endpoint, client-defined shapes; good for mobile apps with variable network conditions.
- **WebSockets**: persistent full-duplex channel after an HTTP upgrade - chat, live updates, games.
- SSE (server-sent events) for one-way server push (notifications, live scores).

## Sessions, cookies and tokens

- **Cookie + session**: session id in a cookie, data on the server (or Redis). Simple revocation.
- **JWT**: stateless token with signature; client holds it; no server lookup - but revocation is hard and tokens must be short-lived.
- See authentication_authorization.md for the full picture (OAuth, SSO, RBAC).

## Server architecture patterns

- Layered: controllers -> services -> repositories.
- Clean architecture / dependency injection for testability.
- Caching (Redis), queues (BullMQ, Celery, Kafka) for background work (emails, images, reports).
- Rate limiting, retries with backoff, circuit breakers for third-party calls.
- Observability: structured logs, metrics (Prometheus), tracing.

## Common interview questions

- Design a REST API for X (orders, tweets, bookings).
- How does Node.js handle thousands of concurrent connections? (Event loop, non-blocking IO - not threads)
- Cookie vs token authentication - pros and cons.
- How do you prevent SQL injection and XSS?
- How would you make an API idempotent?
- What is middleware and where do you use it?

## Tips and edge cases

- Have one stack you can write production-quality code in instantly; interviewers probe depth there.
- Always discuss: validation, auth, errors, logging, and how the endpoint scales.
- Mention idempotency for writes, pagination for lists, and rate limiting - the senior checklist.
- Security basics in every answer: input validation, parameterized queries, HTTPS, secrets in env vars.

## Further Reading

- [Node.js Learn - nodejs.org](https://nodejs.org/en/learn) - Official tutorials.
- [Django Documentation](https://docs.djangoproject.com/en/stable/) - Models, views, auth.
- [Spring Guides](https://spring.io/guides) - Getting started with Spring Boot.
- [REST API Design - Microsoft](https://learn.microsoft.com/en-us/azure/architecture/best-practices/api-design) - Conventions that interviewers expect.
