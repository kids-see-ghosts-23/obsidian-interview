# Kubernetes

## Table of Contents

- [The problem Kubernetes solves](#the-problem-kubernetes-solves)
- [Core objects](#core-objects)
- [Key behaviors](#key-behaviors)
- [Common Interview Questions](#common-interview-questions)
- [Common mistakes beginners make](#common-mistakes-beginners-make)
- [Quick revision summary](#quick-revision-summary)
- [Tips and Edge Cases](#tips-and-edge-cases)
- [Further Reading](#further-reading)


Kubernetes is the orchestration layer that product companies run in production, and DevOps/platform rounds at 15-20 LPA companies test its core concepts. You do not need to be an admin - you need to know the object model and how it fits with Docker. Think of a busy restaurant: Docker is the kitchen recipe (containers), and Kubernetes is the manager who assigns waiters to tables, restarts anyone who faints, and shuffles tables when the crowd grows.

## The problem Kubernetes solves

Docker runs containers; Kubernetes runs them at scale: scheduling across machines, self-healing, scaling, rolling updates, service discovery, and config management. Declarative desired state + reconciliation loop is the core idea: you declare "I want 3 replicas", and Kubernetes continuously works to make reality match that declaration.

## Core objects

- **Pod**: the smallest unit - one or more containers sharing a network namespace. Usually one container per pod.
- **Deployment**: manages a set of identical pods - desired replicas, rolling updates, rollbacks.
- **Service**: stable network endpoint (ClusterIP, NodePort, LoadBalancer) that load-balances to pods; pods are ephemeral, services are not.
- **ConfigMap / Secret**: configuration and sensitive data injected into pods.
- **Ingress**: HTTP routing rules (host/path) into services; TLS termination.
- **Namespace**: logical partitioning of a cluster.
- **DaemonSet** (one pod per node), **StatefulSet** (stable identity for stateful apps), **Job/CronJob**.

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: web
spec:
  replicas: 3
  selector:
    matchLabels: { app: web }
  template:
    metadata:
      labels: { app: web }
    spec:
      containers:
        - name: web
          image: myapp:1.4
          ports: [{ containerPort: 8000 }]
          envFrom:
            - configMapRef: { name: app-config }
```

The one-line memory: Deployment = desired pods, Service = stable endpoint, ConfigMap = config, Ingress = HTTP routing, Secret = sensitive config.

## Key behaviors

- **Self-healing**: liveness probes restart dead containers; readiness probes remove unready pods from services.
- **Scaling**: `kubectl scale` or Horizontal Pod Autoscaler based on CPU/memory/custom metrics.
- **Rolling updates**: deployments update pods gradually; `kubectl rollout status/undo` for rollback.
- **Scheduling**: the scheduler places pods on nodes with enough resources; resource requests/limits drive placement and guarantees.
- **Control plane vs workers**: API server, scheduler, controller-manager, etcd (control plane); kubelet + kube-proxy (workers).

The liveness-vs-readiness distinction is a favourite: liveness asks "is the app alive? if not, restart it"; readiness asks "is the app ready to serve traffic? if not, pull it from the Service". A slow-but-alive app should fail readiness, not liveness.

## Common Interview Questions

- Pod vs container vs deployment.
- How does Kubernetes know a container is healthy? (liveness/readiness probes)
- How do services route to pods? (Label selector + endpoints; kube-proxy rules)
- Deployment strategies: rolling vs recreate vs blue-green vs canary.
- Stateful vs stateless workloads in Kubernetes (StatefulSet vs Deployment).
- What is etcd and why is it critical? (The cluster's source of truth)

## Common mistakes beginners make

- Confusing Deployment (pods) with Service (routing) — they work together.
- No resource requests/limits -> noisy neighbors and scheduler chaos.
- Scaling stateful databases into Kubernetes without thinking about persistent volumes and backups.
- Treating pods as stable (they are ephemeral — that is why Services exist).
- Skipping probes, then wondering why a half-broken pod keeps serving traffic.

## Quick revision summary

- Declarative desired state + reconciliation loop = the core idea.
- Pod (unit) -> Deployment (replicas) -> Service (endpoint) -> Ingress (HTTP routing).
- Probes: liveness = restart; readiness = stop serving.
- Control plane (API server, scheduler, etcd) vs workers (kubelet, kube-proxy).
- Builds on [Docker](docker.md); ships through [CI/CD](ci_cd.md).

## Tips and Edge Cases

- For interviews, one line each: "Deployment = desired pods; Service = stable endpoint; ConfigMap = config; Ingress = HTTP routing."
- Resources: always set requests and limits; explain what happens without them (scheduling chaos, noisy neighbors).
- Know that stateful databases are usually NOT the first thing you move to K8s (operational cost) - a mature trade-off answer.
- Tie to CI/CD: build image -> push registry -> update deployment (kubectl set image or GitOps with ArgoCD).
- Kubernetes runs on [cloud basics](basics.md) infrastructure — EC2/ECS/EKS under the hood.

## Further Reading

- [Kubernetes Concepts Overview](https://kubernetes.io/docs/concepts/overview/) - The object model explained.
- [Kubernetes Tutorials](https://kubernetes.io/docs/tutorials/) - Hands-on basics.
- [Deployments - Kubernetes Docs](https://kubernetes.io/docs/concepts/workloads/controllers/deployment/) - Rolling updates and rollbacks.
- [Services, Networking - Kubernetes Docs](https://kubernetes.io/docs/concepts/services-networking/service/) - How traffic reaches pods.

## Related Topics

- [docker.md](docker.md)
- [basics.md](basics.md)
- [ci_cd.md](ci_cd.md)
- [deploying_projects.md](../projects/deploying_projects.md)

*Generated by job-prep-cli on 2026-08-05.*
