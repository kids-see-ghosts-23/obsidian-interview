# Cloud Basics (AWS)

## Table of Contents

- [Core AWS services](#core-aws-services)
- [Shared responsibility model](#shared-responsibility-model)
- [Pricing and cost concepts](#pricing-and-cost-concepts)
- [Deployment basics](#deployment-basics)
- [Common Interview Questions](#common-interview-questions)
- [Common mistakes beginners make](#common-mistakes-beginners-make)
- [Quick revision summary](#quick-revision-summary)
- [Tips and Edge Cases](#tips-and-edge-cases)
- [Further Reading](#further-reading)


Cloud questions appear in system design and DevOps rounds at 15-20 LPA companies. AWS dominates in India, so know the core services (EC2, S3, Lambda, IAM, VPC) and the shared responsibility model well. Think of AWS as a huge rental warehouse: EC2 is a rented computer, S3 is a rented storage room, Lambda is a vending machine that only runs when someone presses a button, and IAM is the security guard checking every ID.

## Core AWS services

- **EC2**: virtual machines - pick instance type by workload (compute vs memory vs GPU), auto scaling groups, EBS volumes for storage.
- **S3**: object storage - buckets and keys, durability 11 nines, storage classes (Standard, IA, Glacier), static website hosting, presigned URLs.
- **Lambda**: serverless functions - event-driven, pay per invocation, cold starts, 15-minute limit.
- **IAM**: identity and access management - users, groups, roles, policies (JSON), least privilege.
- **VPC**: virtual private cloud - subnets, route tables, security groups (stateful firewalls), NAT gateways, load balancers (ALB/NLB).
- **RDS / DynamoDB**: managed relational DB vs serverless NoSQL (on-demand scaling).
- **Other common ones**: CloudFront (CDN), SQS/SNS (queue/notifications), CloudWatch (logs/metrics), ECR/EKS (containers), Route 53 (DNS).

The EC2-vs-Lambda question is the classic: EC2 = always-on servers you manage (predictable long-running load, you patch the OS); Lambda = code that runs on events (spiky or low traffic, no server management, but cold starts and a 15-minute cap). The managed-services instinct — "use Lambda unless I need persistent state or long-running processes" — is what interviewers reward.

## Shared responsibility model

- **AWS**: security OF the cloud - physical infrastructure, hardware, network, hypervisor.
- **You**: security IN the cloud - data, IAM, OS patching on EC2, network config, encryption keys.
- Manager serverless (Lambda, RDS) shifts more responsibility to AWS - a good point to make in interviews.

The crisp two-liner: AWS protects the building; you protect what is inside it. The more managed the service, the less you own — Lambda/RDS hand over OS and patching, EC2 keeps them with you.

## Pricing and cost concepts

- On-demand (flexible, highest), reserved (commit 1-3 years, up to 70% cheaper), spot (interruptible, cheapest).
- Serverless pay-per-request; data egress charges - design to minimize egress (CDN, compressing payloads).
- Right-sizing, auto scaling, and lifecycle policies (move old S3 data to Glacier) are the standard cost levers.

## Deployment basics

- Deploy via: EC2 + systemd, containers on ECS/EKS, or Lambda; managed PaaS alternatives (Vercel, Railway, Heroku) for smaller projects.
- Environment config via env vars / secrets managers, never in code or images.
- Monitoring: CloudWatch metrics, alarms, structured logs; health checks + auto-healing (restart, scale).

## Common Interview Questions

- Explain EC2 vs Lambda - when would you use each?
- What is IAM and how do you enforce least privilege?
- How does S3 achieve 99.999999999% durability?
- What is the shared responsibility model?
- How would you host a static site cheaply? (S3 + CloudFront)
- How do you handle a traffic spike? (Auto scaling, load balancer, caching, queues)

## Common mistakes beginners make

- Leaving IAM keys in code or repos (use roles and secret stores).
- Opening ports to 0.0.0.0 in security groups (use least-access rules).
- Treating EC2 as "the" AWS answer when Lambda or a PaaS fits better.
- Forgetting egress costs when designing data flow.
- Ignoring multi-AZ for anything important (single point of failure).

## Quick revision summary

- EC2 = servers you manage; Lambda = event-driven code; S3 = object storage; IAM = permissions; VPC = network.
- Shared responsibility: AWS secures the cloud, you secure what is in it.
- On-demand vs reserved vs spot; egress costs; lifecycle policies for cost.
- Managed services (multi-AZ, RDS, Lambda) remove operational burden — say so in design answers.

## Tips and Edge Cases

- The shared responsibility model is the most asked single concept - have a crisp two-line answer.
- For system design answers, mention multi-AZ deployments and managed services to remove operational burden.
- Build one deployed project (see [deploying projects](../projects/deploying_projects.md)) so you can speak from experience.
- Security defaults to name: IAM roles over long-lived keys, security groups over open ports, encrypted buckets.
- Containers and orchestration build on this — see [Docker](docker.md) and [Kubernetes](kubernetes.md).

## Further Reading

- [AWS EC2 Documentation](https://docs.aws.amazon.com/ec2/) - Instances, storage, scaling.
- [AWS S3 Documentation](https://docs.aws.amazon.com/s3/) - Storage classes and features.
- [AWS Lambda Documentation](https://docs.aws.amazon.com/lambda/) - Serverless computing.
- [Shared Responsibility Model - AWS](https://aws.amazon.com/compliance/shared-responsibility-model/) - Official model.

## Related Topics

- [docker.md](docker.md)
- [kubernetes.md](kubernetes.md)
- [ci_cd.md](ci_cd.md)
- [scalability.md](../system_design/scalability.md)
- [deploying_projects.md](../projects/deploying_projects.md)

*Generated by job-prep-cli on 2026-08-05.*
