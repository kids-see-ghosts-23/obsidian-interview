# Deploying Projects

A project that is deployed is worth ten that are not - deployment shows production awareness that 15-20 LPA interviews explicitly test. This note covers getting a project live, configuring environments, CI/CD, monitoring and cost control.

## Where to deploy

- **Managed PaaS**: Render, Railway, Vercel (frontend), Fly.io - fastest path; great for portfolio projects.
- **AWS**: EC2 (full control), Elastic Beanstalk, ECS Fargate (containers without managing servers), Lambda (serverless).
- **Docker**: containerize locally, push to a registry, run on any host - the transferable skill.

Recommended starter stack: frontend on Vercel, backend + Postgres on Railway/Render, S3 for uploads. Add a custom domain via a free DNS provider.

## Environment configuration

- Environment variables per environment (dev, staging, prod) - never committed.
- `.env.example` documents required vars; CI injects real values from its secret store.
- Managed secrets (AWS Secrets Manager, Doppler, Vercel env) for anything sensitive.
- Migrations run as a release step, before new code serves traffic.

## CI/CD for projects

- GitHub Actions pipeline: lint -> test -> build -> deploy on main merge.
- Deploy via action (e.g., Vercel/Railway deploys) or `docker build` + push + `kubectl set image`/SSH pull.
- Add a health check after deploy; rollback = redeploy previous image.
- See ci_cd.md for pipeline design.

## Monitoring and observability

- Logs: structured JSON; view via platform or aggregate with a simple setup (Axiom, Better Stack free tiers).
- Metrics: uptime checks (UptimeRobot), request latency and error rate dashboards (Grafana + Prometheus if you want to learn infra).
- Alerts: on 5xx spikes, failed health checks, and database connection exhaustion.
- Error tracking: Sentry free tier catches runtime errors with stack traces.

## Cost control

- PaaS free/hobby tiers cover most portfolio projects; shut down instances when unused.
- Watch egress costs on S3/CloudFront; compress and cache aggressively.
- Managed DBs are often the biggest cost - use the free tier or a small instance.

## Common interview questions

- How do you deploy your project and why did you choose that path?
- How do you handle secrets in production?
- What happens when a deploy breaks? (Health check, rollback, logs)
- How do you know your app is healthy in production? (Health endpoints, uptime, metrics, alerts)
- How would you deploy a zero-downtime update? (Rolling/blue-green; see ci_cd.md)

## Tips and edge cases

- Have a live URL on your resume and a 2-minute demo video; interviewers verify.
- Write a small "ops" section in your README: how to run, how to deploy, how to roll back.
- Know the deployment steps of your own project cold - every step is fair game.
- Mention HTTPS (auto via PaaS), custom domain, and backups (DB snapshots) - the unglamorous checks that impress.

## Further Reading

- [Vercel Documentation](https://vercel.com/docs) - Deploying frontends and serverless functions.
- [Railway Docs](https://docs.railway.com/) - Backend + database hosting.
- [Render Documentation](https://render.com/docs) - Web services, databases, cron jobs.
- [AWS Elastic Beanstalk Docs](https://docs.aws.amazon.com/elasticbeanstalk/) - Classic managed deployment on AWS.
