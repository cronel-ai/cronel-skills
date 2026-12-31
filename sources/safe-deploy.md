The steps are a way of working. The facts are about Kubernetes; 1.38 was the current release on 2026-12-31.

| Claim | Source | Version | Checked |
|---|---|---|---|
| A stalled rollout is only reported (`progressDeadlineSeconds`, default 600) | https://kubernetes.io/docs/concepts/workloads/controllers/deployment/#failed-deployment | 1.38 | 2026-12-31 |
| `rollout undo` brings back the pod template only | https://kubernetes.io/docs/concepts/workloads/controllers/deployment/#rolling-back-a-deployment | 1.38 | 2026-12-31 |
| Defaults for `maxUnavailable`, `maxSurge`, `minReadySeconds`, `revisionHistoryLimit` | https://kubernetes.io/docs/concepts/workloads/controllers/deployment/#writing-a-deployment-spec | 1.38 | 2026-12-31 |
| Badly made liveness probes can lead to cascading failures; startup probe holds the others back | https://kubernetes.io/docs/concepts/workloads/pods/probes/ | 1.38 | 2026-12-31 |
| Stop signal and removal from the endpoints happen at the same time; grace period of 30 seconds | https://kubernetes.io/docs/concepts/workloads/pods/pod-termination/ | 1.38 | 2026-12-31 |
| `preStop` counts towards the grace period; `sleep` action | https://kubernetes.io/docs/concepts/containers/container-lifecycle-hooks/ | 1.38 | 2026-12-31 |
