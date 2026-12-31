# Stopping and health

## Why it takes ten seconds to stop

`docker stop` sends SIGTERM to process 1, waits 10 seconds, then kills. Kubernetes does the same with 30 seconds. Three common reasons why the program hears nothing:

1. **A shell is process 1.** `CMD node server.js` runs through `/bin/sh -c`. Write `CMD ["node", "server.js"]`. In a start script, end with `exec "$@"`, so that the program takes the shell's place.
2. **A package manager is process 1.** Start the program itself, not `npm start` or `yarn start`.
3. **The program has no handler.** Linux does not apply the default action of a signal to process 1. A program without its own SIGTERM handler ignores it there, although the same program stops at once on your machine.

Best is a handler in the program:

```js
process.on('SIGTERM', () => {
  server.close(() => process.exit(0));   // takes no new connections, finishes the open ones
  setTimeout(() => process.exit(1), 8000).unref();
});
```

Close the database after the last request, not before. Keep the program's own limit below that of the platform.

If the program cannot be changed, or if it starts child processes that nobody collects, put a small init in front: `docker run --init`, `init: true` in Compose, or `tini` in the image.

Some servers want another signal for a clean stop. `STOPSIGNAL` sets it, and `docker stop` and Kubernetes both use it.

## Health

```dockerfile
HEALTHCHECK --interval=30s --timeout=3s --start-period=60s --start-interval=2s --retries=3 \
  CMD ["node", "dist/healthcheck.js"]
```

- `--start-interval` needs Docker Engine 25 or later. During the start period it asks often, so that the container is ready early.
- Slim images have no `curl`. Do not install it for this; use the program's own language.
- The check asks this program only. If it also asks the database, a short break of the database makes every container unhealthy at once.
- Docker marks the container as unhealthy but does not restart it. In Compose, others can wait for it with `depends_on: { api: { condition: service_healthy } }`.
- For Kubernetes, write the probes in the pod's definition. The `safe-deploy` skill has the details.

## Common surprises after `USER`

- *Permission denied* on a cache or upload folder: create it in the Dockerfile with `RUN mkdir -p /data && chown 1000:1000 /data` before `USER`. A named volume that is new takes over that owner. A folder of the host keeps its own.
- `COPY --link --chown=node:node` fails, because `--link` sees no user names. Use numbers.
- The user has no home folder it can write to. Set the tool's cache folder to `/tmp`.
