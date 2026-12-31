---
name: docker-image
description: Writes a Dockerfile whose image is small, builds from cache, runs without root, stops cleanly and holds no secret, and Compose files that keep their data. Use it when you write or repair a Dockerfile or a Compose file, when a build is slow or an image is large, or when a container is killed on every stop.
license: MIT
metadata:
  version: "1.1"
---

# Docker image

1. **Ask where it runs:** Compose, Kubernetes or a hosting platform, and on which processor. Built on an ARM laptop, an image starts on an AMD64 server only if you build it with `--platform linux/amd64`. Before you write or change a Compose file, read `references/compose.md`.
2. **Write `.dockerignore` first:** `.git`, `.env*`, `node_modules`, build output, local databases. Without it, `COPY . .` puts them into a layer and breaks the cache on every commit.
3. **Build in one stage, run in another.** An example for Node.js; keep the shape, use the project's tools and versions:
   ```dockerfile
   # syntax=docker/dockerfile:1
   FROM node:26-slim AS build
   WORKDIR /app
   COPY package.json package-lock.json ./
   RUN --mount=type=secret,id=npmrc,target=/root/.npmrc,required=true npm ci
   COPY . .
   RUN npm run build && npm prune --omit=dev

   FROM node:26-slim
   ENV NODE_ENV=production
   WORKDIR /app
   COPY --from=build /app/package.json ./
   COPY --from=build /app/node_modules ./node_modules
   COPY --from=build /app/dist ./dist
   USER 1000:1000
   CMD ["node", "dist/server.js"]
   ```
   What changes rarely comes first: manifest and lock file, install, then the source.
4. **Secrets only through a secret mount.** `ARG` and `ENV` stay readable in the image's history, and a file deleted in a later layer is still in the earlier one. Leave the mount out if no private registry is needed. Without `required=true`, a missing secret is no error.
5. **No root.** Give `USER` as a number; Kubernetes with `runAsNonRoot` cannot check a name. Leave the program files owned by root, so that the program cannot change itself. Create the folders it writes to and give it only those.
6. **Let it stop.** Use the list form of `CMD`. With `CMD npm start`, the signal reaches a shell or npm and not your program, and after ten seconds it is killed in the middle of its requests. For a health check or a slow stop, read `references/signals-and-health.md`.
7. **Pin the base** by version and digest when builds must be repeatable, and let a bot raise the digest. A digest nobody raises gets no security fixes. When builds are slow or must repeat exactly, read `references/cache-and-repeatable-builds.md`.

**Check it.** Say so before a build that downloads a lot.

```sh
docker build --check .                                    # warnings only, builds nothing
docker build --secret id=npmrc,src="$HOME/.npmrc" -t app:test .
docker history --no-trunc app:test                        # no secret, no surprising size
docker run --rm app:test id                               # not uid 0
docker run -d --rm --name t --read-only --tmpfs /tmp app:test
time docker stop t                                        # well under 10 seconds
```

**Stop and ask** before you push an image or delete images and volumes.

Done when these checks pass and a change of one source file does not install the packages again.
