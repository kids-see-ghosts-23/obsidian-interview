# CI/CD

## Table of Contents

- [The pipeline stages](#the-pipeline-stages)
- [GitHub Actions vs Jenkins](#github-actions-vs-jenkins)
- [Deployment strategies](#deployment-strategies)
- [Quality gates and safety](#quality-gates-and-safety)
- [Common Interview Questions](#common-interview-questions)
- [Common mistakes beginners make](#common-mistakes-beginners-make)
- [Quick revision summary](#quick-revision-summary)
- [Tips and Edge Cases](#tips-and-edge-cases)
- [Further Reading](#further-reading)


Continuous integration and delivery is the "how do you ship" question in 15-20 LPA interviews. Interviewers check that you can design a pipeline: lint -> test -> build -> deploy, with quality gates and safe rollouts. Think of an assembly line: every car gets the same quality checks at the same stations (CI), and a finished car only leaves the factory after passing every gate (CD).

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

The CI-vs-CD distinction in one sentence: CI proves the code is good; CD ships it safely. Continuous deployment removes even the manual approval — only for teams with strong automated tests and rollbacks.

## GitHub Actions vs Jenkins

- **GitHub Actions**: YAML workflows, hosted runners, tight GitHub integration - the default for most teams in India.
- **Jenkins**: self-hosted, plugin-rich, fine-grained control - legacy enterprises and regulated environments.
- Others: GitLab CI, CircleCI, Travis. Know the pipeline *concepts*; the tool is secondary.

## Deployment strategies

- **Rolling**: replace instances gradually - no downtime, mixed versions briefly.
- **Blue-green**: run the new version (green) alongside old (blue), switch the load balancer, roll back by switching back.
- **Canary**: ship to a small % of users, watch metrics, ramp up.
- **Feature flags**: ship code behind flags, release features without deploys.

The zero-downtime answer: "rolling or blue-green to avoid downtime, canary when I want metric-based confidence, feature flags to decouple deploy from release". That one sentence covers the whole question.

## Quality gates and safety

- Gates: lint, type checks, unit tests, integration tests, build, security scan (SAST), container scan, artifact promotion.
- Never let failing tests block the team twice - fix or revert fast.
- Secrets: inject from the CI secret store, never in YAML.
- Rollback is a first-class feature: keep the previous artifact deployable and rehearse rollbacks.

The "immutable artifact" idea: build the container image once in CI, then promote that exact artifact through staging to production. No rebuilding in prod — what you tested is what you ship. This is why [Docker](docker.md) and CI/CD are always discussed together.

## Common Interview Questions

- What is the difference between CI and CD?
- Design a CI/CD pipeline for a Node/React/Python app.
- How do you deploy without downtime? (Rolling/blue-green/canary)
- How do you run tests in parallel / speed up CI? (Caching, test sharding, matrix builds)
- How do you roll back a bad production release?

## Common mistakes beginners make

- Putting secrets directly in workflow YAML.
- Deploying from a laptop instead of a pipeline (no reproducibility).
- No rollback plan — "fix forward" only.
- Skipping staging, so production surprises happen every release.
- Rebuilding artifacts in production instead of promoting immutable images.

## Quick revision summary

- CI = verify every push (lint, tests, build); CD = deployable on every pass; continuous deployment = auto-ship.
- Strategies: rolling (no downtime), blue-green (instant rollback), canary (metric-gated), feature flags (decouple release).
- Quality gates + secrets from stores + rehearsed rollbacks.
- Build once, promote the same artifact everywhere.

## Tips and Edge Cases

- The pipeline answer: every PR runs lint + tests + build; main branch deploys to staging; approved releases deploy to prod with canary + rollback.
- Mention caching dependencies and caching build artifacts - interviewers like practical speed-ups.
- Tie to Docker: build once, ship the same image through every environment - "immutable artifacts".
- "Fail fast" and "everything as code" are the two phrases that anchor CI/CD answers.
- Pipelines deploy to [Kubernetes](kubernetes.md) clusters or [cloud](basics.md) hosts, and the git side lives in [version control](../version_control/git.md).

## Further Reading

- [GitHub Actions Documentation](https://docs.github.com/en/actions) - Workflows, runners, examples.
- [Jenkins Documentation](https://www.jenkins.io/doc/) - Pipeline syntax and plugins.
- [Continuous Delivery - Martin Fowler](https://martinfowler.com/bliki/ContinuousDelivery.html) - Definitions and principles.
- [Blue-Green Deployment - Martin Fowler](https://martinfowler.com/bliki/BlueGreenDeployment.html) - The classic strategy.

## Related Topics

- [basics.md](basics.md)
- [docker.md](docker.md)
- [kubernetes.md](kubernetes.md)
- [git.md](../version_control/git.md)
- [deploying_projects.md](../projects/deploying_projects.md)

*Generated by job-prep-cli on 2026-08-05.*
