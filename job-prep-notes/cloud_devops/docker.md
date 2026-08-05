# Docker

## Table of Contents

- [The mental model](#the-mental-model)
- [Core commands](#core-commands)
- [Volumes and networking](#volumes-and-networking)
- [Docker Compose](#docker-compose)
- [Best practices](#best-practices)
- [Common Interview Questions](#common-interview-questions)
- [Common mistakes beginners make](#common-mistakes-beginners-make)
- [Quick revision summary](#quick-revision-summary)
- [Tips and Edge Cases](#tips-and-edge-cases)
- [Further Reading](#further-reading)


Docker knowledge is assumed for almost every 15-20 LPA role in India - you will be asked to containerize a service, explain images vs containers, or debug a Dockerfile. Learn the mental model first, then the commands. Think of an image as a frozen TV dinner (everything pre-packaged) and a container as the same dinner being cooked on your stove — identical recipe, isolated from every other meal.

## The mental model

- **Image**: an immutable snapshot (filesystem + config) - the blueprint.
- **Container**: a running instance of an image - isolated process with its own filesystem view.
- Containers share the host kernel - that is why they are lighter than VMs (which run full guest OSes).
- **Layers**: each Dockerfile instruction creates a read-only layer; layers are cached and reused - order matters for caching efficiency.

```dockerfile
FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt      # cache-friendly: deps first
COPY . .
EXPOSE 8000
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

Why does order matter? Docker caches each layer; when a layer's instruction changes, that layer and everything after it rebuilds. Dependencies change rarely, code changes constantly — so copy `requirements.txt` and install deps BEFORE copying the code. The container ships the same artifact through dev, test, and prod — the "immutable artifact" principle that makes [CI/CD](ci_cd.md) reliable.

## Core commands

- Build/run: `docker build -t myapp .`, `docker run -p 8000:8000 myapp`.
- Lifecycle: `docker ps`, `docker stop`, `docker rm`, `docker images`, `docker rmi`.
- Debug: `docker logs <id>`, `docker exec -it <id> sh`, `docker inspect`.
- Cleanup: `docker system prune`.

## Volumes and networking

- Containers are ephemeral: writes are lost on removal unless persisted.
- **Volumes** (`-v mydata:/data`) and **bind mounts** (`-v ./src:/app`) persist data; named volumes are preferred.
- Networking: bridge (default), host, none; containers talk over a user-defined bridge network by service name.

## Docker Compose

- Define multi-container apps (web + db + cache) in `docker-compose.yml` with one command: `docker compose up`.

```yaml
services:
  web:
    build: .
    ports: ["8000:8000"]
    depends_on:
      - db
  db:
    image: postgres:16
    environment:
      POSTGRES_PASSWORD: secret
    volumes:
      - pgdata:/var/lib/postgresql/data
volumes:
  pgdata:
```

## Best practices

- Use small base images (`-slim`, alpine), multi-stage builds to drop build tooling from runtime images.
- Order Dockerfile steps by change frequency (deps before code) to maximize layer cache hits.
- Run as a non-root user; pin image tags; scan for vulnerabilities.
- Never bake secrets into images - use env vars/secrets at runtime.

Multi-stage builds in one line: build in a fat image with compilers, then copy only the compiled output into a slim runtime image. The result is a fraction of the size and no build tools in production.

## Common Interview Questions

- Image vs container; Docker vs VM.
- How do Docker layers work and why does order matter?
- How do you persist data in Docker?
- What is Docker Compose for?
- How is Docker different from Kubernetes? (Docker = container runtime/build; Kubernetes = orchestration at scale.)

## Common mistakes beginners make

- Putting secrets in the Dockerfile (they end up in image layers — recoverable by anyone with the image).
- Copying code before dependencies, nuking the layer cache on every change.
- Running as root in the container.
- Not persisting data, then "losing the database" when the container is removed.
- Using `latest` tags in production (unreproducible builds).

## Quick revision summary

- Image = blueprint; container = running instance; layers = cached build steps.
- Order the Dockerfile by change frequency (deps first) for cache hits.
- Volumes persist data; compose wires multi-container apps.
- Multi-stage builds shrink images; never bake secrets.
- Kubernetes orchestrates containers at scale — see [Kubernetes](kubernetes.md).

## Tips and Edge Cases

- "It works on my machine" solved by containers is the classic framing - use it.
- For performance, note the overhead is small (kernel sharing) but not zero; on macOS/Windows Docker runs in a VM.
- If asked to debug: `docker logs`, then `exec` in, then check image layers - show the debugging sequence.
- Multi-stage builds earn immediate senior credit - mention them for large images.
- Containerized apps deploy on AWS ECS/EKS or any host — connect to [cloud basics](basics.md) and [deploying projects](../projects/deploying_projects.md).

## Further Reading

- [Docker Get Started](https://docs.docker.com/get-started/) - The official tutorial.
- [Docker Compose Documentation](https://docs.docker.com/compose/) - Multi-container apps.
- [Best Practices for Writing Dockerfiles](https://docs.docker.com/develop/develop-images/dockerfile_best-practices/) - Layering and caching.
- [Docker vs VMs - Docker Blog](https://www.docker.com/blog/containers-vs-virtual-machines/) - The mental model.

## Related Topics

- [kubernetes.md](kubernetes.md)
- [ci_cd.md](ci_cd.md)
- [basics.md](basics.md)
- [deploying_projects.md](../projects/deploying_projects.md)

*Generated by job-prep-cli on 2026-08-05.*
