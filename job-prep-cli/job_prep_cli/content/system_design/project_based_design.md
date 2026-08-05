# Project-Based Design

Interviewers at 15-20 LPA companies grill your resume projects as a design exercise: they pick one of your projects and ask you to walk through architecture decisions, trade-offs and failure modes. This note prepares you to own that conversation.

## Why projects are grilled

Your project is evidence you can build. Interviewers probe:

- Why this tech stack? (Justify choices, not "it was in the tutorial")
- How is the code organized? (Layering, modules, interfaces)
- What was the hardest problem and how did you solve it?
- What would you do differently at 10x users?
- Design details: database schema, caching, auth flow, deployment.

## Architecture decisions to defend

- **Layering**: presentation -> application/service -> domain -> infrastructure. State why separation matters (testability, maintainability).
- **API boundary**: what does the frontend consume? REST vs GraphQL choice.
- **Database schema**: entities, relationships, indexes, why SQL vs NoSQL.
- **State management**: where does state live (server, client, cache)?
- **Background jobs**: email, notifications, report generation - queues not inline.
- **Deployment**: how is it hosted, how do you release updates?

## The walkthrough structure

1. One-liner: what does it do and who is it for?
2. High-level diagram: client -> API -> service -> DB + cache/queue.
3. Database schema sketch with key indexes.
4. Three interesting implementation details (auth, realtime, payments, search).
5. Failure scenarios: what happens if the DB dies, a third-party API is slow, or traffic spikes?
6. Scaling plan: cache, read replicas, sharding, queue.

## Making projects resume-worthy

- Solve a real problem with real users, even a small set.
- Document the architecture in the README with a diagram.
- Write tests (unit + integration + at least one E2E) - mention test coverage in interviews.
- Deploy it publicly; have a live URL and a demo video.
- Keep a "design decisions" section in the repo: alternatives considered and why rejected.

## Common interview questions

- "Walk me through your e-commerce project's architecture."
- "Why did you choose MongoDB over Postgres for this?"
- "How would you handle a spike of 10,000 concurrent users on your app?"
- "How does your chat feature guarantee message delivery?"
- "What would you refactor if you had two more weeks?"

## Tips and edge cases

- Prepare 2 projects deeply rather than 5 shallowly - quality over quantity for the design grill.
- For every tech choice, have a "I chose X because ... and the trade-off is ..." answer ready.
- Honesty beats bluster: saying "I would do Y differently now" is a strength signal.
- Know your own schema and code paths; interviewers notice faked project depth quickly.

## Further Reading

- [The Twelve-Factor App](https://12factor.net/) - Principles behind production-grade project architecture.
- [System Design Primer - GitHub](https://github.com/donnemartin/system-design-primer) - Reference for scaling discussions.
- [Architecture of Open Source Applications](https://aosabook.org/en/) - Real project architectures to study.
- [RisingStack Node.js Best Practices](https://github.com/goldbergyoni/nodebestpractices) - Production structuring (language-agnostic ideas).
