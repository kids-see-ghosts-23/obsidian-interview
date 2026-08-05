# API Design

## Table of Contents

- [RESTful conventions](#restful-conventions)
- [Pagination, filtering and sorting](#pagination-filtering-and-sorting)
- [Versioning](#versioning)
- [Rate limiting](#rate-limiting)
- [GraphQL vs REST](#graphql-vs-rest)
- [Common Interview Questions](#common-interview-questions)
- [Common mistakes beginners make](#common-mistakes-beginners-make)
- [Quick revision summary](#quick-revision-summary)
- [Tips and Edge Cases](#tips-and-edge-cases)
- [Further Reading](#further-reading)


API design is tested in both LLD/HLD rounds and backend interviews at 15-20 LPA companies. Interviewers check REST conventions, error handling, versioning, rate limiting and pagination - the things every real API needs. Think of an API as a restaurant menu: the waiter (HTTP request) takes your order (endpoint), and the kitchen (server) returns a dish (response) with clear rules for what is available and what went wrong.

## RESTful conventions

- Resources as nouns in plural: `GET /users`, `POST /orders`.
- HTTP methods map to operations: GET (read), POST (create), PUT (replace), PATCH (partial update), DELETE (remove).
- Use the right status codes: 200 OK, 201 Created, 204 No Content, 400 Bad Request, 401 Unauthorized, 403 Forbidden, 404 Not Found, 409 Conflict, 422 Validation, 429 Too Many Requests, 500/502/503 server errors.
- Idempotency: GET/PUT/DELETE should be idempotent; POST is not. Payments need an idempotency key.

```json
// Design a clean response envelope
{
  "data": { "id": 123, "name": "karan" },
  "meta": { "page": 1, "per_page": 20, "total": 340 }
}
```

The distinction between 401 (not authenticated — "who are you?") and 403 (not authorized — "you are known but not allowed") is a favourite interview probe. The auth mechanics behind those codes live in [authentication and authorization](../web_development/authentication_authorization.md).

## Pagination, filtering and sorting

- **Offset/limit**: `?page=2&limit=20` - simple, but slow on huge tables and inconsistent during inserts.
- **Cursor-based**: `?after=<opaque_token>` - stable and fast, preferred for feeds. The cursor encodes a position, so new rows inserted at the front do not shift pages.
- Filtering: `?status=active&min_price=100`; sorting: `?sort=-created_at` (minus = desc).

Rule of thumb: offset pagination for admin tables and small datasets; cursor pagination for user-facing feeds (Instagram, Twitter style).

## Versioning

- **URI versioning**: `/v1/users` - most common, visible, breaks less.
- Header versioning: `Accept: application/vnd.api+json;version=2` - cleaner URLs, hidden.
- Query-param versioning: `?version=2` - easy but pollutes URLs.
- Policy: support one version behind, deprecate with a timeline. Say "I'd support v1 and v2 simultaneously, with a sunset date and a migration guide" — that sentence signals production experience.

## Rate limiting

- **Token bucket**: fixed capacity, refills at a rate - allows bursts, most common.
- **Leaky bucket**: processes at a fixed rate - smooths bursts.
- Fixed window vs sliding window (sliding window log/counter avoids boundary bursts).
- Return `429` with `Retry-After`; add `X-RateLimit-*` headers.
- Distributed rate limiting: Redis counters/Lua scripts, or a rate-limit layer. This is a classic HLD question — see [high-level design](high_level_design.md).

## GraphQL vs REST

- GraphQL: single endpoint, client picks fields and nested data, no over/under-fetching, but harder caching, no native HTTP caching, query cost control needed.
- REST: predictable caching (ETags), simple to reason about, more round trips.
- Choice in interviews: REST for simple CRUD and caching-heavy reads; GraphQL for aggregated, client-driven UIs.

## Common Interview Questions

- Design a REST API for a social media feed or an e-commerce catalog.
- How would you version an API that 10,000 clients use?
- Design a rate limiter (also a classic HLD).
- Pagination: offset vs cursor - when each?
- How do you make a payment API idempotent?

## Common mistakes beginners make

- Using verbs in URLs (`/getUsers`) instead of nouns + methods.
- Returning 200 for every outcome (no error semantics).
- Skipping pagination on list endpoints entirely.
- Breaking clients with breaking changes instead of versioning.
- No rate limits on public endpoints (abuse, cost blowup).
- Inconsistent error shapes across endpoints — always use a structured envelope.

## Quick revision summary

- Nouns + methods + correct status codes; 401 vs 403; idempotent writes.
- Cursor pagination for feeds; offset for admin tables.
- Version with /v1, support one behind, sunset timeline.
- Token bucket for rate limiting; 429 + Retry-After.
- Envelope: data + meta + errors; document with OpenAPI.

## Tips and Edge Cases

- Always mention idempotency for any write API that could be retried.
- Errors should be structured (code, message, details) - never just an HTML page or empty body.
- Security basics: authentication headers, input validation, rate limits, CORS, HTTPS.
- Say "I would add OpenAPI/Swagger docs" - it signals production experience.
- API design pairs with [backend development](../web_development/backend.md) — the same conventions apply when you build the actual server.

## Further Reading

- [REST API Design - Microsoft Azure Architecture](https://learn.microsoft.com/en-us/azure/architecture/best-practices/api-design) - Practical conventions.
- [HTTP Status Codes - MDN](https://developer.mozilla.org/en-US/docs/Web/HTTP/Status) - Full reference.
- [GraphQL Learn](https://graphql.org/learn/) - Spec and rationale.
- [Rate Limiting - System Design Primer](https://github.com/donnemartin/system-design-primer/blob/master/solutions/system_design/rate_limiter/README.md) - Worked design.

## Related Topics

- [backend.md](../web_development/backend.md)
- [high_level_design.md](high_level_design.md)
- [authentication_authorization.md](../web_development/authentication_authorization.md)
- [scalability.md](scalability.md)
- [computer_networks.md](../core_cs/computer_networks.md)
- [project_architecture.md](../projects/project_architecture.md)
- [project_based_design.md](project_based_design.md)
- [real_world_tradeoffs.md](real_world_tradeoffs.md)

*Generated by job-prep-cli on 2026-08-05.*
