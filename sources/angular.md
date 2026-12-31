Angular 22.3.4 was the current release on 2026-12-31 (22.0.0 of 2026-06-03, 21.0.0 of 2025-11-19); the last fixed 21 was 21.2.28 (npm registry).

| Claim | Source | Version | Checked |
|---|---|---|---|
| Without `changeDetection` a component is `OnPush`; `Eager` keeps the old behaviour and is written in by a migration; route parameters inherited; removed functions; `min` and `max` take numbers; TypeScript 6 | https://github.com/angular/angular/blob/main/CHANGELOG.md | 22.0.0 | 2026-12-31 |
| `Eager` is another name for `Default` | https://github.com/angular/angular/blob/main/CHANGELOG.md | 21.2.0 | 2026-12-31 |
| No zone.js by default; what makes Angular look again; `NgZone.onStable` never fires; `PendingTasks`; reactive forms do not refresh the page; `whenStable()` and `detectChanges()` | https://angular.dev/guide/zoneless | 22.3 (default since 21) | 2026-12-31 |
| Migration that adds `provideZoneChangeDetection`; `BootstrapContext`; `lastSuccessfulNavigation` is a signal | https://github.com/angular/angular/blob/main/CHANGELOG.md | 21.0.0 | 2026-12-31 |
| Signals: identity, reads after `await` | https://angular.dev/guide/signals | 22.3 | 2026-12-31 |
| `effect` is not for copying state; `linkedSignal` | https://angular.dev/guide/signals/effect | 22.3 | 2026-12-31 |
| `resource`: `params`, `value()` throws, `hasValue()`, `id` goes into the HTML; marked as public API of 22.0 | https://angular.dev/guide/signals/resource , `packages/core/src/resource/api.ts` | 22.3 | 2026-12-31 |
| `httpResource` sends at once and is not for changes | https://angular.dev/guide/http/http-resource | 22.3 | 2026-12-31 |
| `HttpClient` uses `fetch`; `withXhr` for upload progress, not on the server | https://angular.dev/guide/http/setup | 22.3 | 2026-12-31 |
| Guards are not access control | https://angular.dev/guide/routing/route-guards | 22.3 | 2026-12-31 |
| Signal forms: stable since 22, reactive forms stay, empty values, plain objects only, `submission` | https://angular.dev/guide/forms/signals/overview , https://angular.dev/guide/forms/signals/comparison , https://angular.dev/guide/forms/signals/models , https://angular.dev/guide/forms/signals/form-submission | 22.3 | 2026-12-31 |
| Vitest for new projects; `fakeAsync` needs zone.js | https://angular.dev/guide/testing/migrating-to-vitest | 22.3 | 2026-12-31 |
| Node and TypeScript ranges, supported versions | https://angular.dev/reference/versions | 22.3 | 2026-12-31 |
| Hosts, 400, `trustProxyHeaders` | https://angular.dev/best-practices/security | 22.3 | 2026-12-31 |
| Answers of `HttpClient` in the HTML, `transferCache` | https://angular.dev/guide/ssr | 22.3 | 2026-12-31 |
| Own changes to the page break hydration | https://angular.dev/guide/hydration | 22.3 | 2026-12-31 |
| Script injection in server rendering, no fix for 20 | https://github.com/angular/angular/security/advisories | 22.3.4, 21.2.28 | 2026-12-31 |
