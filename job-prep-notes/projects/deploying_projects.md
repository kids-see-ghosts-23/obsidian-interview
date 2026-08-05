# Deploying Projects

## Table of Contents

- [Where to deploy](#where-to-deploy)
- [Environment configuration](#environment-configuration)
- [CI/CD for projects](#cicd-for-projects)
- [Monitoring and observability](#monitoring-and-observability)
- [Cost control](#cost-control)
- [Common Interview Questions](#common-interview-questions)
- [Common mistakes beginners make](#common-mistakes-beginners-make)
- [Quick revision summary](#quick-revision-summary)
- [Tips and Edge Cases](#tips-and-edge-cases)
- [Further Reading](#further-reading)


A project that is deployed is worth ten that are not - deployment shows production awareness that 15-20 LPA interviews explicitly test. This note covers getting a project live, configuring environments, CI/CD, monitoring and cost control. Think of deployment as opening a restaurant: the recipe (code) is done, but you still need a location (host), a supply line (database), and a way to know when the kitchen is on fire (monitoring).

## Where to deploy

- **Managed PaaS**: Render, Railway, Vercel (frontend), Fly.io - fastest path; great for portfolio projects.
- **AWS**: EC2 (full control), Elastic Beanstalk, ECS Fargate (containers without managing servers), Lambda (serverless).
- **Docker**: containerize locally, push to a registry, run on any host - the transferable skill.

Recommended starter stack: frontend on Vercel, backend + Postgres on Railway/Render, S3 for uploads. Add a custom domain via a free DNS provider. The Docker route connects to [cloud basics](../cloud_devops/basics.md) and [Docker](../cloud_devops/docker.md) — containerize once, deploy anywhere.

## Environment configuration

- Environment variables per environment (dev, staging, prod) - never committed.
- `.env.example` documents required vars; CI injects real values from its secret store.
- Managed secrets (AWS Secrets Manager, Doppler, Vercel env) for anything sensitive.
- Migrations run as a release step, before new code serves traffic.

The migration rule is a classic production gotcha: new code expects new columns, so run migrations before (or atomically with) the deploy. Say "migrations run as a release step before traffic switches" and you have out-answered most candidates.

## CI/CD for projects

- GitHub Actions pipeline: lint -> test -> build -> deploy on main merge.
- Deploy via action (e.g., Vercel/Railway deploys) or `docker build` + push + `kubectl set image`/SSH pull.
- Add a health check after deploy; rollback = redeploy previous image.
- See [CI/CD](../cloud_devops/ci_cd.md) for pipeline design.

## Monitoring and observability

- Logs: structured JSON; view via platform or aggregate with a simple setup (Axiom, Better Stack free tiers).
- Metrics: uptime checks (UptimeRobot), request latency and error rate dashboards (Grafana + Prometheus if you want to learn infra).
- Alerts: on 5xx spikes, failed health checks, and database connection exhaustion.
- Error tracking: Sentry free tier catches runtime errors with stack traces.

The minimum viable observability stack for a portfolio project: a `/healthz` endpoint, uptime monitoring, structured logs, and Sentry. Name all four and the interviewer knows you think about production.

## Cost control

- PaaS free/hobby tiers cover most portfolio projects; shut down instances when unused.
- Watch egress costs on S3/CloudFront; compress and cache aggressively.
- Managed DBs are often the biggest cost - use the free tier or a small instance.

## Common Interview Questions

- How do you deploy your project and why did you choose that path?
- How do you handle secrets in production?
- What happens when a deploy breaks? (Health check, rollback, logs)
- How do you know your app is healthy in production? (Health endpoints, uptime, metrics, alerts)
- How would you deploy a zero-downtime update? (Rolling/blue-green; see [CI/CD](../cloud_devops/ci_cd.md))

## Common mistakes beginners make

- Deploying without HTTPS (PaaS gives it free — never skip it).
- Committing `.env` files with real secrets.
- No health check or rollback plan for the first broken deploy.
- Ignoring the database: no backups, no migration plan.
- Letting costs run away (always-on big instances for a demo app).

## Quick revision summary

- PaaS (Vercel/Railway/Render) for speed; AWS for control; Docker for portability.
- Env vars per environment, secrets in stores, migrations before traffic.
- GitHub Actions: lint -> test -> build -> deploy; health check + rollback.
- Observability: /healthz + uptime + structured logs + Sentry.
- Watch cost: free tiers, shut down unused, cache and compress egress.

## Tips and Edge Cases

- Have a live URL on your resume and a 2-minute demo video; interviewers verify.
- Write a small "ops" section in your README: how to run, how to deploy, how to roll back.
- Know the deployment steps of your own project cold - every step is fair game.
- Mention HTTPS (auto via PaaS), custom domain, and backups (DB snapshots) - the unglamorous checks that impress.
- A deployed project also feeds your [resume guidelines](../resume_interview/resume_guidelines.md) — quantify its usage if you can.

## Further Reading

- [Vercel Documentation](https://vercel.com/docs) - Deploying frontends and serverless functions.
- [Railway Docs](https://docs.railway.com/) - Backend + database hosting.
- [Render Documentation](https://render.com/docs) - Web services, databases, cron jobs.
- [AWS Elastic Beanstalk Docs](https://docs.aws.amazon.com/elasticbeanstalk/) - Classic managed deployment on AWS.

## Related Topics

- [basics.md](../cloud_devops/basics.md)
- [docker.md](../cloud_devops/docker.md)
- [ci_cd.md](../cloud_devops/ci_cd.md)
- [project_architecture.md](project_architecture.md)
- [project_ideas.md](project_ideas.md)
- [portfolio_tips.md](../resume_interview/portfolio_tips.md)
- [project_based_design.md](../system_design/project_based_design.md)
- [scalability.md](../system_design/scalability.md)
- [backend.md](../web_development/backend.md)

*Generated by job-prep-cli on 2026-08-05.*
