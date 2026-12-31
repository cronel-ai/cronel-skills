Current on 2026-12-31: Docker Engine 29.10, BuildKit 0.35, Dockerfile syntax 1.29, Node.js 26 is the active LTS line.

| Claim | Source | Version | Checked |
|---|---|---|---|
| Build arguments are visible in `docker history` and in provenance | https://docs.docker.com/reference/dockerfile/#arg | 1.29 | 2026-12-31 |
| Secret mounts, `required` is false by default, `env` option | https://docs.docker.com/reference/dockerfile/#run---mounttypesecret | 1.29 | 2026-12-31 |
| A changed secret does not invalidate the cache; `COPY` ignores the modification time; `RUN` is compared by its text; `SOURCE_DATE_EPOCH` affects `WORKDIR` | https://docs.docker.com/build/cache/invalidation/ | | 2026-12-31 |
| `--link` copies into an empty file system, needs numeric ids, does not follow symlinks | https://docs.docker.com/reference/dockerfile/#copy---link | 1.29 | 2026-12-31 |
| `COPY --parents` since 1.20 | https://docs.docker.com/reference/dockerfile/#copy | 1.29 | 2026-12-31 |
| `HEALTHCHECK` options; `--start-interval` needs Engine 25 | https://docs.docker.com/reference/dockerfile/#healthcheck | 1.29 | 2026-12-31 |
| `docker stop` waits 10 seconds for Linux containers; `STOPSIGNAL` | https://docs.docker.com/reference/cli/docker/container/stop/ | 29 | 2026-12-31 |
| Node.js as process 1, `--init`, start `node` and not `npm` | https://github.com/nodejs/docker-node/blob/main/docs/BestPractices.md | | 2026-12-31 |
| `server.close()` also closes idle connections (since Node.js 19) | https://nodejs.org/api/http.html#serverclosecallback | 26 | 2026-12-31 |
| Digest pinning and its downside | https://docs.docker.com/build/building/best-practices/#pin-base-image-versions | | 2026-12-31 |
| `docker build --check` | https://docs.docker.com/build/checks/ | buildx 0.15 or later | 2026-12-31 |
| `mode=max` caches all stages; cache mounts are not kept in the GitHub Actions cache | https://docs.docker.com/build/cache/backends/, https://docs.docker.com/build/ci/github-actions/cache/ | | 2026-12-31 |
| `rewrite-timestamp`, `SOURCE_DATE_EPOCH` | https://github.com/moby/buildkit/blob/master/docs/build-repro.md | 0.35 | 2026-12-31 |
| `runAsNonRoot` cannot verify a user name | https://github.com/kubernetes/kubernetes/blob/master/pkg/kubelet/kuberuntime/security_context_others.go | 1.38 | 2026-12-31 |
| Node.js 26 LTS dates | https://github.com/nodejs/Release/blob/main/schedule.json | | 2026-12-31 |
