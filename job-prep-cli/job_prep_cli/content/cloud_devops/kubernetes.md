# Kubernetes

Kubernetes is the orchestration layer that product companies run in production, and DevOps/platform rounds at 15-20 LPA companies test its core concepts. You do not need to be an admin - you need to know the object model and how it fits with Docker.

## The problem Kubernetes solves

Docker runs containers; Kubernetes runs them at scale: scheduling across machines, self-healing, scaling, rolling updates, service discovery, and config management. Declarative desired state + reconciliation loop is the core idea.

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

## Key behaviors

- **Self-healing**: liveness probes restart dead containers; readiness probes remove unready pods from services.
- **Scaling**: `kubectl scale` or Horizontal Pod Autoscaler based on CPU/memory/custom metrics.
- **Rolling updates**: deployments update pods gradually; `kubectl rollout status/undo` for rollback.
- **Scheduling**: the scheduler places pods on nodes with enough resources; resource requests/limits drive placement and guarantees.
- **Control plane vs workers**: API server, scheduler, controller-manager, etcd (control plane); kubelet + kube-proxy (workers).

## Common interview questions

- Pod vs container vs deployment.
- How does Kubernetes know a container is healthy? (liveness/readiness probes)
- How do services route to pods? (Label selector + endpoints; kube-proxy rules)
- Deployment strategies: rolling vs recreate vs blue-green vs canary.
- Stateful vs stateless workloads in Kubernetes (StatefulSet vs Deployment).
- What is etcd and why is it critical? (The cluster's source of truth)

## Tips and edge cases

- For interviews, one line each: "Deployment = desired pods; Service = stable endpoint; ConfigMap = config; Ingress = HTTP routing."
- Resources: always set requests and limits; explain what happens without them (scheduling chaos, noisy neighbors).
- Know that stateful databases are usually NOT the first thing you move to K8s (operational cost) - a mature trade-off answer.
- Tie to CI/CD: build image -> push registry -> update deployment (kubectl set image or GitOps with ArgoCD).

## Further Reading

- [Kubernetes Concepts Overview](https://kubernetes.io/docs/concepts/overview/) - The object model explained.
- [Kubernetes Tutorials](https://kubernetes.io/docs/tutorials/) - Hands-on basics.
- [Deployments - Kubernetes Docs](https://kubernetes.io/docs/concepts/workloads/controllers/deployment/) - Rolling updates and rollbacks.
- [Services, Networking - Kubernetes Docs](https://kubernetes.io/docs/concepts/services-networking/service/) - How traffic reaches pods.
