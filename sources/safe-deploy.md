The steps are a way of working. The facts are about Kubernetes (1.38 was the current release on 2026-12-31) and Vercel.

| Claim | Source | Version | Checked |
|---|---|---|---|
| A stalled rollout is only reported (`progressDeadlineSeconds`, default 600) | https://kubernetes.io/docs/concepts/workloads/controllers/deployment/#failed-deployment | 1.38 | 2026-12-31 |
| `rollout undo` brings back the pod template only | https://kubernetes.io/docs/concepts/workloads/controllers/deployment/#rolling-back-a-deployment | 1.38 | 2026-12-31 |
| Defaults for `maxUnavailable`, `maxSurge`, `minReadySeconds`, `revisionHistoryLimit` | https://kubernetes.io/docs/concepts/workloads/controllers/deployment/#writing-a-deployment-spec | 1.38 | 2026-12-31 |
| Badly made liveness probes can lead to cascading failures; startup probe holds the others back | https://kubernetes.io/docs/concepts/workloads/pods/probes/ | 1.38 | 2026-12-31 |
| Stop signal and removal from the endpoints happen at the same time; grace period of 30 seconds | https://kubernetes.io/docs/concepts/workloads/pods/pod-termination/ | 1.38 | 2026-12-31 |
| `preStop` counts towards the grace period; `sleep` action | https://kubernetes.io/docs/concepts/containers/container-lifecycle-hooks/ | 1.38 | 2026-12-31 |
| An autoscaler and `spec.replicas`; how to take the line out | https://kubernetes.io/docs/concepts/workloads/autoscaling/horizontal-pod-autoscale/ | 1.38 | 2026-12-31 |
| Vercel: promoting a preview builds again, staged builds, `--skip-domain`, the generated address | https://vercel.com/docs/deployments/promoting-a-deployment | current | 2026-12-31 |
| Vercel: what a rollback keeps, pushes no longer go live by themselves, Hobby plan | https://vercel.com/docs/instant-rollback | current | 2026-12-31 |
| Vercel: changed variables take effect with the next deployment | https://vercel.com/docs/environment-variables | current | 2026-12-31 |
| Vercel: scheduled jobs can run twice or overlap | https://vercel.com/docs/schedules/cron-jobs/manage-cron-jobs | current | 2026-12-31 |
