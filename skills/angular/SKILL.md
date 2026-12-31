---
name: angular
description: Writes Angular components whose changes reach the screen under the change detection of the installed version, with signals, resources, forms and tests that fit it. Use it when you work in an Angular app, a value changes but the page does not, tests pass while the app stands still, or you upgrade to version 21 or 22.
license: MIT
metadata:
  version: "1.0"
---

# Angular

Two defaults turned round. New apps from 21 on have no zone.js, and from 22 on a component that says nothing about it is `OnPush`. Code that only sets a field then changes nothing on the screen, and no error tells you.

1. **Find out how this component notices a change:** the version in `node_modules/@angular/core/package.json`, `zone.js` in the `polyfills` of `angular.json`, and `changeDetection` in the component.

   | You find | A plain field set in a timer, a promise or `subscribe` |
   |---|---|
   | zone.js, and `Eager` or `Default`, or nothing before 22 | Shows |
   | `OnPush`, or nothing from 22 on | Does not show |
   | No zone.js | Does not show |

   The upgrade to 22 wrote `Eager` into old components so that they go on working. Take it out only after their state has moved to signals.
2. **Put state that the template shows into a signal:**
   ```ts
   user?: User;                                     // wrong where the table says so
   load() { this.api.user().subscribe(u => (this.user = u)); }

   readonly user = signal<User | undefined>(undefined);   // right
   load() { this.api.user().subscribe(u => this.user.set(u)); }
   ```
   A signal compares by identity: `list.update(l => [...l, item])`, not `push`.
3. **Compute with `computed`,** or `linkedSignal` when people can also change the value. Do not copy one signal into another with `effect`. Signals read after an `await` are not followed.
4. **Read data with `httpResource` or `resource`** where the app does so already or runs 22, which made them stable. The option is `params`. `value()` throws after a failed request, so ask `hasValue()` first. They send by themselves and cancel by themselves: save with `HttpClient`.
5. **A route guard protects nothing.** It runs in the browser. The server checks each request.
6. **Leave existing forms as they are.** Reactive forms are still supported. Without zone.js, `setValue` and `patchValue` do not refresh the page; show the value through a signal.
7. **Test what the app does.** In new tests write `await fixture.whenStable()`. `detectChanges()` forces a refresh and hides that the app never makes one. Do not rewrite old suites for this. New projects run Vitest, older ones Karma; use what is there.

Before you raise the version, write signal forms or work on server rendering, read `references/version-22.md`.

Done when the production build and the tests pass, and in the running app the new value appears after the answer arrives, without a click.
