# Project Ideas

## Table of Contents

- [The selection criteria](#the-selection-criteria)
- [High-ROI project ideas](#high-roi-project-ideas)
- [Tech stacks that interviewers respect](#tech-stacks-that-interviewers-respect)
- [How to make projects resume-worthy](#how-to-make-projects-resume-worthy)
- [Common Interview Questions](#common-interview-questions)
- [Common mistakes beginners make](#common-mistakes-beginners-make)
- [Quick revision summary](#quick-revision-summary)
- [Tips and Edge Cases](#tips-and-edge-cases)
- [Further Reading](#further-reading)


Projects are the credibility engine of a 15-20 LPA resume - interviewers grill them as design exercises. Build 2-3 projects that are real, deployed and interesting enough to defend; this note lists the highest-ROI ideas with tech stacks. A good project is a conversation starter: it should let the interviewer ask the questions you already know how to answer.

## The selection criteria

Pick projects that show: full-stack depth, a non-trivial design decision, some scale thinking, and something you can demo. Avoid todo apps and tutorial clones.

- Has real users (even 10 friends) - you will discuss real feedback.
- Has a database with a non-trivial schema.
- Has at least one hard problem (realtime, payments, search, concurrency, caching).
- Is deployed with a live URL.

The hard-problem rule matters most: interviewers probe "what was difficult?" — your project needs a real answer (race conditions, idempotent payments, fan-out, realtime ordering).

## High-ROI project ideas

- **E-commerce store**: products, cart, orders, inventory, payments (Razorpay/Stripe test mode), admin panel. Full-stack coverage: auth, orders DB, payments idempotency, image storage (S3), search.
- **Social media / discussion platform**: posts, feeds, likes, comments, follows, notifications. Covers fan-out-on-write vs fan-out-on-read (a great interview discussion).
- **Blog platform / CMS**: markdown editing, SEO, comments, analytics dashboard.
- **URL shortener**: redirects, click analytics, TTLs, rate limiting - maps directly to a classic HLD question (see [high-level design](../system_design/high_level_design.md)).
- **Realtime chat**: WebSockets, presence, unread counts, message persistence - another HLD classic.
- **Expense splitter (Splitwise clone)**: groups, balances, settle-ups - interesting state modeling.
- **Task/kanban board**: drag-and-drop, permissions, activity log.
- **Inventory / billing system for a small business**: ugly domain, great for showing modeling skill.

## Tech stacks that interviewers respect

- **Frontend**: React + TypeScript + Vite; Tailwind for styling; TanStack Query for data. Depth here pairs with the [frontend](../web_development/frontend.md) note.
- **Backend**: Node/Express or FastAPI or Django; or NestJS/Spring Boot to stand out for Java roles.
- **Database**: Postgres (primary) + Redis (cache/session/queue).
- **Deployment**: Docker + a PaaS (Railway/Render) or AWS EC2; GitHub Actions for CI/CD.
- **Bonus**: add one "wow" - Elasticsearch for search, Kafka for events, monitoring with Prometheus/Grafana.

## How to make projects resume-worthy

- README with architecture diagram, setup instructions, screenshots and a demo link.
- Write tests (unit + integration + one E2E flow) - mention coverage in interviews.
- Document "design decisions" - what you chose and the trade-offs.
- Clean git history with conventional commits - interviewers check your GitHub.

The "design decisions" section is the highest-leverage file in your repo: one bullet per decision ("Postgres over MongoDB because orders need transactions; trade-off: schema migrations are heavier") gives the interviewer ready-made questions you can ace.

## Common Interview Questions

- Walk me through the architecture of your project.
- Why Postgres and not MongoDB for this feature?
- How do you handle payments idempotency / race conditions?
- How would you scale this to 10,000 users?
- What was the hardest bug you fixed?

## Common mistakes beginners make

- Five shallow tutorial projects instead of two deep ones.
- No deployment — "runs on my laptop" is disqualifying.
- A README that is an empty shell (no diagram, no setup, no demo link).
- Faking scale claims ("handles millions of users") — interviewers dig in and find the gap.
- Choosing a stack "because the tutorial used it" with no justification.

## Quick revision summary

- 2 deep, deployed, defensible projects > 5 shallow ones.
- Each needs: non-trivial schema, one hard problem, a live URL, tests, and a design-decisions doc.
- Highest ROI: e-commerce, social feed, realtime chat, URL shortener, splitwise.
- Architecture depth lives in [project architecture](project_architecture.md); shipping in [deploying projects](deploying_projects.md).

## Tips and Edge Cases

- Two deep projects beat five shallow ones; each must survive a 30-minute design grill.
- Deploy everything - "runs on my laptop" is disqualifying for product roles.
- Add one project that touches a domain you want to work in (fintech, realtime, data).
- Time-box: complete one project end-to-end before starting the next.
- Put the projects on your resume the right way — see [resume guidelines](../resume_interview/resume_guidelines.md).

## Further Reading

- [Roadmap.sh](https://roadmap.sh/) - Full-stack roadmaps to fill skill gaps.
- [System Design Primer - GitHub](https://github.com/donnemartin/system-design-primer) - Design questions your projects should let you discuss.
- [Awesome Project Ideas - GitHub](https://github.com/florinpop17/app-ideas) - Tiered project list with requirements.
- [Build Your Own X - GitHub](https://github.com/codecrafters-io/build-your-own-x) - Projects that teach internals.

## Related Topics

- [project_architecture.md](project_architecture.md)
- [deploying_projects.md](deploying_projects.md)
- [frontend.md](../web_development/frontend.md)
- [backend.md](../web_development/backend.md)
- [resume_guidelines.md](../resume_interview/resume_guidelines.md)
- [project_based_design.md](../system_design/project_based_design.md)

*Generated by job-prep-cli on 2026-08-05.*
