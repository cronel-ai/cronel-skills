# Compose files

Checked with Docker Compose from Docker Engine 29. Look at `docker compose version` and at the version of each image first.

```yaml
services:
  api:
    build: .
    ports:
      - "127.0.0.1:3000:3000"          # only this computer
    environment:
      DATABASE_URL: postgres://app:${DB_PASSWORD:?set it in .env}@db:5432/app
    depends_on:
      db:
        condition: service_healthy
  db:
    image: postgres:18
    environment:
      POSTGRES_USER: app
      POSTGRES_DB: app
      POSTGRES_PASSWORD: ${DB_PASSWORD:?set it in .env}
    volumes:
      - db:/var/lib/postgresql         # from version 18; before that …/data
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -h 127.0.0.1 -U $${POSTGRES_USER} -d $${POSTGRES_DB}"]
      interval: 5s
      retries: 10
      start_period: 30s
volumes:
  db:
```

## What goes wrong

- **Ports are open to the whole network.** `"5432:5432"` listens on all addresses, and Docker's own rules come before a firewall like `ufw`. Write `127.0.0.1:` in front. Services in the same file reach each other by name (`db:5432`) and need no `ports` for that.
- **The data is in the wrong place.** The official PostgreSQL image moved its folder in version 18. With the old path `/var/lib/postgresql/data`, the data lands in a nameless volume and seems to be gone after the next `up`. After every change of the path or the version, write a row, run `down` and `up`, and look for the row.
- **A new major version of the database does not read the old files.** Changing `postgres:17` to `18` is a move with dump and restore, not an edit of one line.
- **`depends_on` alone waits only until the container has started,** not until the database answers. Use `condition: service_healthy`, and `service_completed_successfully` for a migration that has to be finished. The app must still be able to connect again later.
- **The health check says yes too early.** On its first start, the PostgreSQL image runs a temporary server that listens only on its socket. `-h 127.0.0.1` asks over the network and waits for the real one.
- **One `$` is replaced by Compose, two reach the container.** Write `$${POSTGRES_USER}` in commands.
- **`localhost` inside a container is the container itself.** Use the name of the service.
- **The source mounted over the image hides `node_modules`.** Add a volume of its own for that folder, or do not mount the source.

## Look before you act

```sh
docker compose config --quiet     # is the file valid?
docker compose ps                 # is everything "healthy"?
docker compose logs --tail=50 api
```

`docker compose config` without `--quiet` prints the passwords it has filled in. Use `--no-interpolate` when you want to read the result.

**`docker compose down -v` deletes the named volumes, and with them the database.** Do not use it to "start fresh" without asking. `down` without `-v` keeps them.

## For a server too?

One server with Compose is a sound choice for a small app. Then add `restart: unless-stopped`, a limit for the logs (the default grows without end), fixed image versions, and a backup that leaves the server. During `up`, a service with one container is away for a moment. If that is not acceptable, say so to the person.
