# Kubernetes: what a rollout does and does not do

Look at the context before every command: `kubectl config current-context`. Look at the change before you apply it: `kubectl diff -f <file>`.

## It stops, but it does not go back

When new pods do not become ready, the rollout stands still and the old pods keep serving. Kubernetes reports this after `progressDeadlineSeconds` (600 by default) and does nothing else. Something has to watch:

```sh
kubectl rollout status deployment/api --timeout=5m || echo 'not finished: decide now'
kubectl rollout undo deployment/api          # only with the agreed yes
```

`undo` brings back the pod template only: image, variables, probes. It does not bring back the number of replicas, a ConfigMap, a Secret, or the database. If the cluster is managed from a Git repository, the next sync overwrites your `undo`; revert the commit there.

A changed ConfigMap or Secret alone starts no rollout. Give each version a new name, or put a hash of it into the pod template. Then `undo` brings back the matching settings too.

## Defaults to look at

| Setting | Default | Why it matters |
|---|---|---|
| `maxUnavailable`, `maxSurge` | 25% each | With 4 replicas, one may be missing during the rollout. Use `maxUnavailable: 0` if you need full strength |
| `minReadySeconds` | 0 | A pod that answers once and falls over after five seconds counts as good. 15 to 30 seconds stop such a rollout early |
| `terminationGracePeriodSeconds` | 30 | Includes the `preStop` hook. Longer requests are cut |
| `revisionHistoryLimit` | 10 | At 0 there is nothing to go back to |

**With an autoscaler, leave `spec.replicas` out of the manifest.** Otherwise each deploy sets the number back, in the middle of the load. But do not simply delete the line: the next apply then drops the Deployment to one pod. With ordinary `kubectl apply`, first take it out with `kubectl apply edit-last-applied deployment/api` (opens an editor), and only then out of the file.

## Three probes, three questions

- **Readiness:** can this pod serve requests now? If not, it gets no traffic but stays alive.
- **Liveness:** is it so stuck that only a restart helps? Do not let it ask the database. When the database is slow, all pods would restart at once, and a slowdown becomes an outage. If you are not sure you need it, leave it out.
- **Startup:** has it finished starting? Until then the other two are not asked. Use it for slow starters instead of a long delay.

## No lost requests while pods change

A pod that is going away gets its stop signal at the same time as it is taken out of the list of targets. For a moment, requests still arrive at a program that is shutting down.

```yaml
spec:
  terminationGracePeriodSeconds: 45
  containers:
    - name: api
      lifecycle:
        preStop:
          sleep: { seconds: 5 }
```

The program then finishes its open requests after SIGTERM. The `docker-image` skill shows how to make sure that the signal arrives.

Try it: send steady requests to staging during a rollout and count the errors. The number should be zero.

## A small share first

A Deployment replaces pods; it does not compare versions. For a real share of the traffic, use what the cluster already has: weights in the Gateway or service mesh, or a rollout controller. Without one, a second Deployment with one replica behind the same Service is a simple start: its share is one pod out of all of them.
