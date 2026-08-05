# Docker

Docker knowledge is assumed for almost every 15-20 LPA role in India - you will be asked to containerize a service, explain images vs containers, or debug a Dockerfile. Learn the mental model first, then the commands.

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

## Common interview questions

- Image vs container; Docker vs VM.
- How do Docker layers work and why does order matter?
- How do you persist data in Docker?
- What is Docker Compose for?
- How is Docker different from Kubernetes? (Docker = container runtime/build; Kubernetes = orchestration at scale.)

## Tips and edge cases

- "It works on my machine" solved by containers is the classic framing - use it.
- For performance, note the overhead is small (kernel sharing) but not zero; on macOS/Windows Docker runs in a VM.
- If asked to debug: `docker logs`, then `exec` in, then check image layers - show the debugging sequence.
- Multi-stage builds earn immediate senior credit - mention them for large images.

## Further Reading

- [Docker Get Started](https://docs.docker.com/get-started/) - The official tutorial.
- [Docker Compose Documentation](https://docs.docker.com/compose/) - Multi-container apps.
- [Best Practices for Writing Dockerfiles](https://docs.docker.com/develop/develop-images/dockerfile_best-practices/) - Layering and caching.
- [Docker vs VMs - Docker Blog](https://www.docker.com/blog/containers-vs-virtual-machines/) - The mental model.
