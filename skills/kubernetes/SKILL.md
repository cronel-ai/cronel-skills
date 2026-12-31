---
name: kubernetes
description: Writes and changes Kubernetes manifests and Helm charts that survive node updates, load and upgrades, and looks at the cluster before it touches it. Use it when you write or review YAML for a cluster, run kubectl or helm, set requests, limits or autoscaling, or have to replace ingress-nginx.
license: MIT
metadata:
  version: "1.0"
---

# Kubernetes

A manifest can be accepted and still do nothing, or fall over at the next node update.

1. **Nothing is applied, deleted, scaled or drained before the person has seen the difference and where it lands:**
   ```sh
   kubectl config current-context
   kubectl diff -n shop -f k8s/                         # exit code 1 means "there are differences"
   kubectl delete -n shop -f old.yaml --dry-run=server  # what would go
   ```
   Write `--context` and `-n` into every command that changes something. Deleting a namespace deletes everything in it. Deleting a volume claim usually deletes the disk, because volumes made on demand have the policy `Delete`. If the cluster follows a Git repository, change it there.
2. **Ask the cluster, not your memory:** `kubectl version`, `kubectl explain <kind>.spec`.
3. **Give every container requests.** The scheduler and an autoscaler on utilisation both need them. A limit without a request becomes the request. Over the memory limit the container is killed; over the CPU limit it is slowed down. With an autoscaler, a new manifest has no `spec.replicas`, or every apply resets it. Deleting the line from a running one drops it to one pod; see the `safe-deploy` skill.
4. **Plan for nodes that go away.** Two replicas or more, on different nodes, and a budget that lets one go:
   ```yaml
   # wrong with replicas: 1, because no node with this pod can ever be drained
   minAvailable: 1
   # right with replicas: 2 or more
   maxUnavailable: 1
   ```
   `kubectl get pdb` must not show 0 under "allowed disruptions" while all is well.
5. **Test a NetworkPolicy with a request that must fail.** Without a network plugin that supports it, the policy is accepted and does nothing. One dash decides the meaning:
   ```yaml
   - namespaceSelector: { matchLabels: { team: shop } }
     podSelector: { matchLabels: { app: api } }   # both must match
   # "- podSelector" on its own line instead: either one is enough
   ```
6. **A Secret is only encoded.** Whoever may create pods in a namespace can read its Secrets. Set `automountServiceAccountToken: false` where the program does not call the cluster.
7. **CronJobs overlap by default.** Set `concurrencyPolicy: Forbid` when two at once do harm, and `timeZone`.
8. **Do not build on ingress-nginx.** It was retired in March 2026 and gets no more fixes. Before you write or move an Ingress, or run Helm, read `references/ingress-and-helm.md`.

Rollouts, probes and going back: `safe-deploy` skill. The image: `docker-image` skill.

**Stop and ask** before anything that removes a volume, a namespace or a custom resource definition, and before `--force`.

Done when `kubectl diff` is empty after the agreed apply, the pods are ready, and the forbidden request was refused.
