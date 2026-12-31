# Angular 21 and 22

Checked with Angular 22.3 (December 2026). 21 and 22 get fixes; 20 and older no longer do.

## Before you raise the version

Ask first, and go one major version at a time with `ng update`, which also changes the code. Read what it changed.

| Version | Needs | What it does to an old app |
|---|---|---|
| 21 | TypeScript 5.9, Node 20.19, 22.12 or 24 | Adds `provideZoneChangeDetection()`, so that zone.js goes on working. `lastSuccessfulNavigation` is a signal. `main.server.ts` passes a `BootstrapContext` on |
| 22 | TypeScript 6.0, not 7; Node 22.22, 24.15 or 26 | Writes `ChangeDetectionStrategy.Eager` into components, and `withXhr()` into `provideHttpClient` |

By hand after 22:

- **Route parameters** of every parent route now arrive in the child. With `:id` in both, look at which one the child reads. The old way is `paramsInheritanceStrategy: 'emptyOnly'`.
- **Upload progress** needs `provideHttpClient(withXhr())`, because `HttpClient` now uses `fetch`, which reports none. Not on the server: there `withXhr` is on its way out and unsafe with redirects. `reportProgress` became `reportUploadProgress` and `reportDownloadProgress`; `withFetch()` can go.
- **Gone:** `ComponentFactoryResolver` (pass the class to `createComponent`), `createNgModuleRef`, `provideRoutes`, Hammer.js gestures.
- `min` and `max` in forms accept only numbers.

## Leaving zone.js

It is a change of its own, not part of an upgrade. Search for these first, because they stop without a message:

- `NgZone.onStable`, `onMicrotaskEmpty`, `onUnstable`: never fire. Use `afterNextRender`. `NgZone.run` may stay.
- Fields set in timers, promises and subscriptions, also in libraries.
- `fakeAsync` and `waitForAsync` in tests.
- Work the server has to wait for: wrap it in `inject(PendingTasks).run(async () => …)`, or `pendingUntilEvent()` for an observable. Otherwise the page is sent without it.

## Signal forms

Stable from 22, there to try in 21. For new forms in an app that uses signals; nobody has to convert a working form.

```ts
readonly model = signal({ email: '' });
readonly f = form(this.model, (p) => { required(p.email, { message: 'Enter your email' }); });
```
```html
<input type="email" [formField]="f.email" />
@if (f.email().touched() && f.email().invalid()) { <p>{{ f.email().errors()[0].message }}</p> }
```

- Import `form`, `FormField` and `required` from `@angular/forms/signals`, and add `FormField` to `imports`.
- `f.email` is the field; call it, `f.email()`, to get its state.
- A property that is `undefined` has no field at all. Use `''` for text and `null` for other empty values.
- Only plain objects and arrays in the model. A `Map` or a class instance is accepted and then misbehaves.
- Bind the form with `[formRoot]` and give `form()` a `submission` action; it blocks a second submit while the first runs.

## Server rendering

- **Every page answers 400** when the host is not in `security.allowedHosts` in `angular.json`. It shows only once deployed. Name the hosts; `*` lets anyone choose the address your server calls.
- Behind a proxy, `X-Forwarded-*` headers are dropped until `trustProxyHeaders` names them. Do that only when the proxy sets them itself.
- A `resource` with an `id` writes its value into the HTML. Never for data of one person.
- `HttpClient` answers are written there too, unless the request carries credentials. For anything private set `transferCache: false`.
- Changing the page with `document` or `innerHTML` before it has come alive in the browser breaks hydration. Do it in `afterNextRender`.
- Below 22.3.4 and 21.2.28 server rendering has published script-injection holes. 20 gets no fix. Tell the person.
