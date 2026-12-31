Current on 2026-12-31: Kubernetes 1.38.0, Helm 4.3.3, Gateway API 1.7.1. The order of the steps, and moving to a new controller by comparing answers side by side, are our way of working.

| Claim | Source | Version | Checked |
|---|---|---|---|
| `kubectl diff` ends with 1 when there are differences | https://kubernetes.io/docs/reference/kubectl/generated/kubectl_diff/ | 1.38 | 2026-12-31 |
| Volumes made on demand inherit the policy of their class, `Delete` by default | https://kubernetes.io/docs/concepts/storage/persistent-volumes/#delete | 1.38 | 2026-12-31 |
| Requests and limits; a limit without a request; killed over memory, slowed over CPU | https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/ | 1.38 | 2026-12-31 |
| An autoscaler on utilisation needs requests; leave out `spec.replicas` | https://kubernetes.io/docs/concepts/workloads/autoscaling/horizontal-pod-autoscale/ | 1.38 | 2026-12-31 |
| A budget without allowed disruptions keeps a drain from ever finishing | https://kubernetes.io/docs/tasks/run-application/configure-pdb/ | 1.38 | 2026-12-31 |
| A NetworkPolicy needs a plugin; one entry with two selectors means both | https://kubernetes.io/docs/concepts/services-networking/network-policies/ | 1.38 | 2026-12-31 |
| Secrets are stored unencrypted by default; whoever may create pods can read them | https://kubernetes.io/docs/concepts/configuration/secret/ | 1.38 | 2026-12-31 |
| `automountServiceAccountToken` | https://kubernetes.io/docs/tasks/configure-pod-container/configure-service-account/ | 1.38 | 2026-12-31 |
| `concurrencyPolicy` is `Allow` by default; `timeZone` | https://kubernetes.io/docs/concepts/workloads/controllers/cron-jobs/ | 1.38 | 2026-12-31 |
| ingress-nginx retired in March 2026; how to find it | https://kubernetes.io/blog/2026/01/29/ingress-nginx-statement/, https://github.com/kubernetes/ingress-nginx (archived) | 1.15.1 is the last release | 2026-12-31 |
| Hidden behaviour of ingress-nginx; the product of F5 is another one | https://kubernetes.io/blog/2026/02/27/ingress-nginx-before-you-migrate/ | | 2026-12-31 |
| The Ingress API is stable and frozen; Gateway is recommended | https://kubernetes.io/docs/concepts/services-networking/ingress/ | 1.38 | 2026-12-31 |
| Gateway API needs definitions and a controller | https://kubernetes.io/docs/concepts/services-networking/gateway/ | 1.38 | 2026-12-31 |
| Renamed flags, server-side apply for new releases, post-renderers as plugins | https://helm.sh/docs/overview/ | 4.3 | 2026-12-31 |
| `--dry-run=server`, `--hide-secret`, `--reuse-values`, `--reset-then-reuse-values` | https://helm.sh/docs/helm/helm_upgrade/ | 4.3 | 2026-12-31 |
| The last values are kept only when no value is passed | https://github.com/helm/helm/blob/v4.3.3/pkg/action/upgrade.go (`reuseValues`) | 4.3.3 | 2026-12-31 |
| Helm neither upgrades nor deletes definitions in `crds/` | https://helm.sh/docs/chart_best_practices/custom_resource_definitions/ | 4.3 | 2026-12-31 |
| `helm.sh/resource-policy: keep` | https://helm.sh/docs/howto/charts_tips_and_tricks/ | 4.3 | 2026-12-31 |
| Volume claims of a StatefulSet stay by default | https://kubernetes.io/docs/concepts/workloads/controllers/statefulset/ | 1.38 | 2026-12-31 |
