Current on 2026-12-31: Docker Engine 29.10, BuildKit 0.35, Dockerfile syntax 1.29, Node.js 26 is the active LTS line.

`pg_isready -h 127.0.0.1` is our own conclusion, not advice from the documentation. It follows from the start script of the image: the temporary server has `listen_addresses=''`, so a check over the socket already succeeds while a check over the network does not.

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
| Compose: published ports are open on all addresses and come before `ufw` | https://docs.docker.com/engine/network/port-publishing/, https://docs.docker.com/engine/network/packet-filtering-firewalls/ | 29 | 2026-12-31 |
| Compose: `depends_on` and its conditions; `$$` | https://docs.docker.com/compose/how-tos/startup-order/, https://docs.docker.com/reference/compose-file/services/ | current | 2026-12-31 |
| Compose: `config` prints filled-in values, `--quiet`, `--no-interpolate` | https://docs.docker.com/reference/cli/docker/compose/config/ | current | 2026-12-31 |
| Compose: `down -v` removes named volumes | https://docs.docker.com/reference/cli/docker/compose/down/ | current | 2026-12-31 |
| Data folder of the PostgreSQL image from version 18 | https://github.com/docker-library/docs/blob/master/postgres/README.md | 18.7 | 2026-12-31 |
| During the first start, a temporary server listens on the socket only | https://github.com/docker-library/postgres/blob/master/docker-entrypoint.sh | 18 | 2026-12-31 |
| A new major version cannot read the old data folder | https://www.postgresql.org/docs/current/upgrading.html | 18 | 2026-12-31 |
| Container logs grow without limit by default | https://docs.docker.com/engine/logging/drivers/json-file/ | 29 | 2026-12-31 |
