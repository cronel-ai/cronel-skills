| Claim | Source | Version | Checked |
|---|---|---|---|
| A transition that is interrupted turns round from its current value and gets shorter | https://www.w3.org/TR/css-transitions-1/#reversing | level 1 | 2026-12-31 |
| Keyframes jump on a second click; `max-height` closes with a delay; `opacity: 0` takes focus and `visibility: hidden` does not; the three CSS examples work | tried in Chromium 160 | 160 | 2026-12-31 |
| `opacity: 0` still gets pointer events and focus | https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/opacity | current | 2026-12-31 |
| `visibility: hidden` cannot get focus and can be part of a transition | https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/visibility | current | 2026-12-31 |
| No transition from `display: none` without `@starting-style`; it has to stand after the open rule | https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@starting-style | current | 2026-12-31 |
| `@starting-style` and `transition-behavior` in all main browsers since 6 August 2024 | https://webstatus.dev/features/starting-style , https://webstatus.dev/features/transition-behavior | current | 2026-12-31 |
| `overlay` and `interpolate-size` only in Chrome and Edge | https://webstatus.dev/features/overlay , https://webstatus.dev/features/interpolate-size | current | 2026-12-31 |
| View transitions: inside a page since 14 October 2025, between pages since 8 December 2026 | https://webstatus.dev/features/view-transitions , https://webstatus.dev/features/cross-document-view-transitions | current | 2026-12-31 |
| Both pages of the same origin; how a view transition is started | https://developer.mozilla.org/en-US/docs/Web/API/View_Transition_API/Using | current | 2026-12-31 |
| Two visible elements with the same `view-transition-name` cancel the transition | https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/view-transition-name | current | 2026-12-31 |
| No duration means no `transitionend` | https://developer.mozilla.org/en-US/docs/Web/API/Element/transitionend_event | current | 2026-12-31 |
| `hover` tells whether the main input can hover | https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/hover | current | 2026-12-31 |
| Movement that starts by itself, lasts over five seconds and stands beside other content needs a pause | https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide.html | WCAG 2.2, 2.2.2 | 2026-12-31 |
| `reducedMotion` is `"never"` by default; `"user"` stops transform and layout animations | https://motion.dev/docs/react-motion-config , https://motion.dev/docs/react-accessibility | 15.1 | 2026-12-31 |
| `x`, `y`, `scale` run on the graphics processor since 14.2 | changelog of https://github.com/motiondivision/motion | 14.2.0 | 2026-12-31 |
| `motion` replaces `framer-motion`, import from `motion/react` | https://motion.dev/docs/react-upgrade-guide | 15.1 | 2026-12-31 |
| Direct children of `AnimatePresence` need a unique `key` | https://motion.dev/docs/react-animate-presence | 15.1 | 2026-12-31 |
| React has `<ViewTransition>` | https://react.dev/reference/react/ViewTransition | 19.3 | 2026-12-31 |

The durations and the advice when not to animate are our own rule of thumb.
