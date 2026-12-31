# Ingress, Gateway and Helm

Checked with Kubernetes 1.38, Gateway API 1.7 and Helm 4.3. Look at `kubectl version` and `helm version` first.

## Which way in

- **ingress-nginx**, the controller of the Kubernetes project, was retired in March 2026. It keeps running, but holes in it are no longer closed. Look whether the cluster has it (this needs the right to read all namespaces):
  ```sh
  kubectl get pods -A --selector app.kubernetes.io/name=ingress-nginx
  kubectl get ingressclass
  ```
  The NGINX Ingress Controller made by F5 is a different product with a similar name. It is not retired.
- **The Ingress API** still works and is stable, but nothing new is added to it. With another controller that is looked after, an Ingress is fine. Use the class the cluster has.
- **Gateway API** is what the project recommends for new work. It needs its resource definitions and a controller in the cluster. `kubectl get gatewayclass` shows whether there is one. If not, installing one is a decision for the person, not a side effect of your manifest.

## Moving away from ingress-nginx

There is no replacement that behaves the same. It did things nobody wrote down in the manifest, and the new controller will not do them:

| What it did | What to check |
|---|---|
| With `use-regex`, a path matched from the start and ignored upper and lower case | Other controllers often want a full match with the exact case |
| `use-regex` or `rewrite-target` on one Ingress changed the matching for **all** paths of that host, also those in other Ingress objects | List all Ingress objects of a host together |
| With only `/my-path/` defined, a request to `/my-path` got a redirect (301) | Without your own redirect rule it is now a 404 |
| It cleaned up paths such as `/a/../b` before matching | Most others do this too, but not all alike. Test it, above all where a path decides about access |

Work in this order:

1. Collect every host, path, annotation and certificate that is used today.
2. Take real paths from the access log and write down the answer to each: status, target, redirect.
3. Put the new way in beside the old one, with its own address.
4. Send the same list to the new address and compare: `curl --resolve shop.example.com:443:<new address> https://shop.example.com/my-path`.
5. Only then change the DNS entry, after a yes. Keep the old one until its log is silent.

A tool can translate the objects, but not every annotation. Read what it warns about.

## Helm

**Look first.** Render, compare, and hide the Secrets, because a dry run prints them:

```sh
helm upgrade shop ./chart -n shop -f values.prod.yaml --dry-run=server --hide-secret
helm get values shop -n shop       # what was set last time, may hold secrets
helm history shop -n shop
```

**What is different in Helm 4** (the old flags still work and print a warning):

| Before | Now |
|---|---|
| `--atomic` | `--rollback-on-failure` |
| `--force` | `--force-replace` |
| `--post-renderer ./script.sh` | the name of a plugin, not a program |
| changes calculated by the client | new releases are applied by the server; releases made with Helm 3 keep the old way until you pass `--server-side=true` |

When the server applies, a field that another tool also sets leads to a conflict instead of being overwritten silently. Find out which tool owns the field. Do not force it.

**Traps in every version**

- `helm upgrade` keeps the last values only when you pass none. With a single `--set`, everything set earlier falls back to the chart's defaults. Always pass the whole set of value files. `--reuse-values` ignores new defaults of a newer chart; `--reset-then-reuse-values` takes them.
- Resource definitions in a chart's `crds/` folder are installed once and never upgraded or deleted by Helm. Read the chart's upgrade notes.
- `helm rollback` brings the manifests back, not the data. A migration that ran in a hook has still run.
- `helm uninstall` removes everything that belongs to the release. Volume claims made by a StatefulSet stay, those written in the chart go, unless they carry the annotation `helm.sh/resource-policy: keep`.
