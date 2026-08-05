# CI/CD

Continuous integration and delivery is the "how do you ship" question in 15-20 LPA interviews. Interviewers check that you can design a pipeline: lint -> test -> build -> deploy, with quality gates and safe rollouts.

## The pipeline stages

- **Continuous Integration (CI)**: merge code often; every push runs lint, unit tests, build - catch problems early.
- **Continuous Delivery (CD)**: every passing commit is deployable to staging automatically; production deploy may be manual approval.
- **Continuous Deployment**: passing commits go to production automatically.

```yaml
# GitHub Actions
name: CI
on: [push, pull_request]
jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with: { node-version: 20 }
      - run: npm ci
      - run: npm test
      - run: npm run build
```

## GitHub Actions vs Jenkins

- **GitHub Actions**: YAML workflows, hosted runners, tight GitHub integration - the default for most teams in India.
- **Jenkins**: self-hosted, plugin-rich, fine-grained control - legacy enterprises and regulated environments.
- Others: GitLab CI, CircleCI, Travis. Know the pipeline *concepts*; the tool is secondary.

## Deployment strategies

- **Rolling**: replace instances gradually - no downtime, mixed versions briefly.
- **Blue-green**: run the new version (green) alongside old (blue), switch the load balancer, roll back by switching back.
- **Canary**: ship to a small % of users, watch metrics, ramp up.
- **Feature flags**: ship code behind flags, release features without deploys.

## Quality gates and safety

- Gates: lint, type checks, unit tests, integration tests, build, security scan (SAST), container scan, artifact promotion.
- Never let failing tests block the team twice - fix or revert fast.
- Secrets: inject from the CI secret store, never in YAML.
- Rollback is a first-class feature: keep the previous artifact deployable and rehearse rollbacks.

## Common interview questions

- What is the difference between CI and CD?
- Design a CI/CD pipeline for a Node/React/Python app.
- How do you deploy without downtime? (Rolling/blue-green/canary)
- How do you run tests in parallel / speed up CI? (Caching, test sharding, matrix builds)
- How do you roll back a bad production release?

## Tips and edge cases

- The pipeline answer: every PR runs lint + tests + build; main branch deploys to staging; approved releases deploy to prod with canary + rollback.
- Mention caching dependencies and caching build artifacts - interviewers like practical speed-ups.
- Tie to Docker: build once, ship the same image through every environment - "immutable artifacts".
- "Fail fast" and "everything as code" are the two phrases that anchor CI/CD answers.

## Further Reading

- [GitHub Actions Documentation](https://docs.github.com/en/actions) - Workflows, runners, examples.
- [Jenkins Documentation](https://www.jenkins.io/doc/) - Pipeline syntax and plugins.
- [Continuous Delivery - Martin Fowler](https://martinfowler.com/bliki/ContinuousDelivery.html) - Definitions and principles.
- [Blue-Green Deployment - Martin Fowler](https://martinfowler.com/bliki/BlueGreenDeployment.html) - The classic strategy.
