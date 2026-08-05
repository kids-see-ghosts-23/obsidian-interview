# Project-Based Design

## Table of Contents

- [Why projects are grilled](#why-projects-are-grilled)
- [Architecture decisions to defend](#architecture-decisions-to-defend)
- [The walkthrough structure (memorize this flow)](#the-walkthrough-structure-memorize-this-flow)
- [Making projects resume-worthy](#making-projects-resume-worthy)
- [Common Interview Questions](#common-interview-questions)
- [Common mistakes beginners make](#common-mistakes-beginners-make)
- [Quick revision summary](#quick-revision-summary)
- [Tips and Edge Cases](#tips-and-edge-cases)
- [Further Reading](#further-reading)


Interviewers at 15-20 LPA companies grill your resume projects as a design exercise: they pick one of your projects and ask you to walk through architecture decisions, trade-offs and failure modes. This note prepares you to own that conversation. The honest secret: a project interview is a mini-HLD plus a mini-LLD about something you built — so the frameworks from [high-level design](high_level_design.md) and [low-level design](low_level_design.md) transfer almost unchanged.

## Why projects are grilled

Your project is evidence you can build. Interviewers probe:

- Why this tech stack? (Justify choices, not "it was in the tutorial")
- How is the code organized? (Layering, modules, interfaces)
- What was the hardest problem and how did you solve it?
- What would you do differently at 10x users?
- Design details: database schema, caching, auth flow, deployment.

## Architecture decisions to defend

- **Layering**: presentation -> application/service -> domain -> infrastructure. State why separation matters (testability, maintainability). This mirrors [low-level design](low_level_design.md) thinking at a code level.
- **API boundary**: what does the frontend consume? REST vs GraphQL choice — see [API design](api_design.md).
- **Database schema**: entities, relationships, indexes, why SQL vs NoSQL — see [SQL vs NoSQL](../databases_sql/sql_vs_nosql.md) and [normalization](../databases_sql/normalization.md).
- **State management**: where does state live (server, client, cache)?
- **Background jobs**: email, notifications, report generation - queues not inline.
- **Deployment**: how is it hosted, how do you release updates?

## The walkthrough structure (memorize this flow)

1. One-liner: what does it do and who is it for?
2. High-level diagram: client -> API -> service -> DB + cache/queue.
3. Database schema sketch with key indexes.
4. Three interesting implementation details (auth, realtime, payments, search).
5. Failure scenarios: what happens if the DB dies, a third-party API is slow, or traffic spikes?
6. Scaling plan: cache, read replicas, sharding, queue — the [scalability](scalability.md) vocabulary.

## Making projects resume-worthy

- Solve a real problem with real users, even a small set.
- Document the architecture in the README with a diagram.
- Write tests (unit + integration + at least one E2E) - mention test coverage in interviews.
- Deploy it publicly; have a live URL and a demo video.
- Keep a "design decisions" section in the repo: alternatives considered and why rejected. This section alone answers half the interview.

## Common Interview Questions

- "Walk me through your e-commerce project's architecture."
- "Why did you choose MongoDB over Postgres for this?"
- "How would you handle a spike of 10,000 concurrent users on your app?"
- "How does your chat feature guarantee message delivery?"
- "What would you refactor if you had two more weeks?"

## Common mistakes beginners make

- Claiming a tech stack without being able to justify it.
- Not knowing their own database schema or table relationships cold.
- Confusing "it works on my machine" with production readiness (no error handling, no logging).
- Overstating scale ("handles millions of users") on a demo project — interviewers see through it.
- No failure-mode awareness: "what happens if the email API is down?" should not be met with silence.

## Quick revision summary

- Project interview = mini-HLD + mini-LLD on your own code.
- Walkthrough: one-liner -> diagram -> schema -> 3 details -> failures -> scaling.
- Justify every tech choice with a trade-off; document decisions in the README.
- 2 deep projects beat 5 shallow ones; know your schema and code paths.

## Tips and Edge Cases

- Prepare 2 projects deeply rather than 5 shallowly - quality over quantity for the design grill.
- For every tech choice, have a "I chose X because ... and the trade-off is ..." answer ready.
- Honesty beats bluster: saying "I would do Y differently now" is a strength signal.
- Know your own schema and code paths; interviewers notice faked project depth quickly.
- For project ideas and stacks to build next, see [project ideas](../projects/project_ideas.md); for deploying them properly, see [deploying projects](../projects/deploying_projects.md).

## Further Reading

- [The Twelve-Factor App](https://12factor.net/) - Principles behind production-grade project architecture.
- [System Design Primer - GitHub](https://github.com/donnemartin/system-design-primer) - Reference for scaling discussions.
- [Architecture of Open Source Applications](https://aosabook.org/en/) - Real project architectures to study.
- [RisingStack Node.js Best Practices](https://github.com/goldbergyoni/nodebestpractices) - Production structuring (language-agnostic ideas).

## Related Topics

- [low_level_design.md](low_level_design.md)
- [high_level_design.md](high_level_design.md)
- [project_architecture.md](../projects/project_architecture.md)
- [real_world_tradeoffs.md](real_world_tradeoffs.md)
- [scalability.md](scalability.md)

*Generated by job-prep-cli on 2026-08-05.*
