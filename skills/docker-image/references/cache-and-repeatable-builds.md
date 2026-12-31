# Cache, size and builds you can repeat

## Which step is built again

A step is taken from the cache when its text and its input files are the same. After the first miss, everything below is built again.

- For `COPY`, the content counts, not the time of the files.
- For `RUN`, only the text counts. `apt-get update` from last month stays in the cache. Write `apt-get update && apt-get install -y --no-install-recommends … && rm -rf /var/lib/apt/lists/*` as one step.
- A changed **secret** does not lead to a new build. Add an `ARG` with a number you raise when that matters.
- An `ARG` with the commit or the time breaks the cache from its first use on. Put it at the very end.
- `COPY --link` keeps a layer valid when the ones below it change, for example with a new base image. It does not follow symbolic links at the destination.
- In a monorepo: `COPY --parents package.json packages/*/package.json ./` keeps the folders (Dockerfile 1.20 or later).

## Cache on CI

The machine is new for every run, so the cache has to be kept outside:

```sh
docker buildx build \
  --cache-from type=registry,ref=registry.example.com/app:cache \
  --cache-to type=registry,ref=registry.example.com/app:cache,mode=max .
```

- Without `mode=max`, only the layers of the last stage are kept, and the slow install in the build stage runs every time.
- `RUN --mount=type=cache` helps on a machine that stays. It is not part of the exported cache, so on fresh CI machines it does nothing.

## Size

Look before you cut: `docker history app:test` shows the size of each step. The usual finds are development packages, the package manager's cache, and a `chown -R` that stores every file a second time. Use `COPY --chown` for that.

An Alpine base is small, but it uses musl instead of glibc. Packages with compiled parts may be missing, be built from source, or behave differently. A `-slim` image avoids that. For a program without an outside runtime, a base without a shell is smaller still; try the health check and your way of looking inside before you choose it.

## The same image again

1. Pin the base: `FROM node:26-slim@sha256:…`. Read the digest with `docker buildx imagetools inspect node:26-slim`; do not make one up.
2. Install from the lock file only: `npm ci`, `pnpm install --frozen-lockfile`, `uv sync --locked`.
3. Hold the times still, if the digest itself has to be equal:
   ```sh
   SOURCE_DATE_EPOCH=$(git log -1 --format=%ct) docker buildx build \
     --output type=image,name=registry.example.com/app:1.4.0,rewrite-timestamp=true .
   ```
   This changes with every commit and breaks the cache from the first `WORKDIR` on. Use it for releases, not for daily builds.
4. Packages from `apt` still change between two days. If that matters, note their versions, or use a base that already has them.

Download files with `ADD --checksum=sha256:… <address> <target>`, so that a changed file stops the build.
