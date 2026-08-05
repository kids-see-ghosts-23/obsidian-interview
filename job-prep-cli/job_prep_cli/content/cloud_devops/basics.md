# Cloud Basics (AWS)

Cloud questions appear in system design and DevOps rounds at 15-20 LPA companies. AWS dominates in India, so know the core services (EC2, S3, Lambda, IAM, VPC) and the shared responsibility model well.

## Core AWS services

- **EC2**: virtual machines - pick instance type by workload (compute vs memory vs GPU), auto scaling groups, EBS volumes for storage.
- **S3**: object storage - buckets and keys, durability 11 nines, storage classes (Standard, IA, Glacier), static website hosting, presigned URLs.
- **Lambda**: serverless functions - event-driven, pay per invocation, cold starts, 15-minute limit.
- **IAM**: identity and access management - users, groups, roles, policies (JSON), least privilege.
- **VPC**: virtual private cloud - subnets, route tables, security groups (stateful firewalls), NAT gateways, load balancers (ALB/NLB).
- **RDS / DynamoDB**: managed relational DB vs serverless NoSQL (on-demand scaling).
- **Other common ones**: CloudFront (CDN), SQS/SNS (queue/notifications), CloudWatch (logs/metrics), ECR/EKS (containers), Route 53 (DNS).

## Shared responsibility model

- **AWS**: security OF the cloud - physical infrastructure, hardware, network, hypervisor.
- **You**: security IN the cloud - data, IAM, OS patching on EC2, network config, encryption keys.
- Manager serverless (Lambda, RDS) shifts more responsibility to AWS - a good point to make in interviews.

## Pricing and cost concepts

- On-demand (flexible, highest), reserved (commit 1-3 years, up to 70% cheaper), spot (interruptible, cheapest).
- Serverless pay-per-request; data egress charges - design to minimize egress (CDN, compressing payloads).
- Right-sizing, auto scaling, and lifecycle policies (move old S3 data to Glacier) are the standard cost levers.

## Deployment basics

- Deploy via: EC2 + systemd, containers on ECS/EKS, or Lambda; managed PaaS alternatives (Vercel, Railway, Heroku) for smaller projects.
- Environment config via env vars / secrets managers, never in code or images.
- Monitoring: CloudWatch metrics, alarms, structured logs; health checks + auto-healing (restart, scale).

## Common interview questions

- Explain EC2 vs Lambda - when would you use each?
- What is IAM and how do you enforce least privilege?
- How does S3 achieve 99.999999999% durability?
- What is the shared responsibility model?
- How would you host a static site cheaply? (S3 + CloudFront)
- How do you handle a traffic spike? (Auto scaling, load balancer, caching, queues)

## Tips and edge cases

- The shared responsibility model is the most asked single concept - have a crisp two-line answer.
- For system design answers, mention multi-AZ deployments and managed services to remove operational burden.
- Build one deployed project (see deploying_projects.md) so you can speak from experience.
- Security defaults to name: IAM roles over long-lived keys, security groups over open ports, encrypted buckets.

## Further Reading

- [AWS EC2 Documentation](https://docs.aws.amazon.com/ec2/) - Instances, storage, scaling.
- [AWS S3 Documentation](https://docs.aws.amazon.com/s3/) - Storage classes and features.
- [AWS Lambda Documentation](https://docs.aws.amazon.com/lambda/) - Serverless computing.
- [Shared Responsibility Model - AWS](https://aws.amazon.com/compliance/shared-responsibility-model/) - Official model.
