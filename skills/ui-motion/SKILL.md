---
name: ui-motion
description: Adds transitions and animations to a web interface that explain a change, can be interrupted and respect people who asked for less movement. Use it when you animate a menu, dialog, toast, list or page change, when a movement feels slow, jumpy or cheap, or when something appears or disappears without its animation.
license: MIT
metadata:
  version: "1.0"
---

# UI motion

Movement shows where something came from or where it went. Movement that explains nothing is a delay.

1. **Ask whether it should move at all.** What people do all day should answer at once: typing, shortcuts, switching tabs. Good reasons are a panel that comes from somewhere, a thing that changes place, a press that was noticed. If you find none, leave it out and say so.
2. **Use what the project has:** its library, durations and curves. If it has none, CSS is enough for most cases. Put two or three durations into variables. As a rule of thumb, 100 to 250 ms, and leaving is faster than coming.
3. **For open and close use a transition, not keyframes.** A transition turns round where it is; a keyframe animation jumps to its first frame when someone clicks again half way.
   ```css
   .panel.open { animation: slide-in .2s; }                       /* wrong */

   .panel { translate: 100% 0; transition: translate .2s ease-out; }  /* right */
   .panel.open { translate: 0 0; }
   ```
4. **Take closed things out of reach.** `opacity: 0` still receives clicks and keyboard focus. Add `visibility: hidden` and put `visibility` into the transition.
5. **Name what moves:** `transition: translate .2s, opacity .2s`, never `all`. Move with `transform`, `translate`, `scale` and `opacity`; `height`, `top` and `margin` make the browser lay out the page again for every frame.
6. **Replace movement for people who asked for less.** Under `prefers-reduced-motion: reduce`, drop sliding and scaling, and keep a short fade or none. The end state still has to arrive: an element that starts at `opacity: 0` stays invisible when only its animation is removed, and without a transition `transitionend` never fires. Libraries may ignore the setting: Motion for React does until you set `<MotionConfig reducedMotion="user">`.
7. **Never make people wait for it.** Focus, typing and clicks work from the first frame. Put hover effects inside `@media (hover: hover)`. Anything that moves by itself for more than five seconds beside other content needs a way to pause it.

Before you animate something that appears, disappears, folds open or changes the page, read `references/enter-and-leave.md`. The usual first try does nothing at all.

Try it: open and close three times quickly; press Tab while it is closed; switch on reduced motion in the browser tools; play it at 10% speed in the animations panel and look for jumps.

Done when a quick second click turns the movement round, nothing closed can be reached, the screen is complete with reduced motion, and you can say in one sentence what each movement explains.
