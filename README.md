# Skills for coding agents

Ninety-three short skills for the places where coding agents go wrong: they misread the request, forget your rules, say "done" too early, write tests that cannot fail, or rely on knowledge from two versions ago.

They work with Claude Code, Codex and every other agent that reads the open [Agent Skills](https://agentskills.io) format. Free to use at work and at home under the [MIT licence](LICENSE).

## Install

Take the ones you need, about ten. Your agent reads the name and description of every installed skill all the time. With too many, [some descriptions are left out](https://code.claude.com/docs/en/skills), and then the agent no longer knows when to open which skill.

```bash
npx skills add cronel-ai/cronel-skills --skill prove-it-works
```

Without `--skill` it shows a list to choose from. In Claude Code you can also add a whole bundle:

```
/plugin marketplace add cronel-ai/cronel-skills
/plugin install honest-and-safe-work@cronel-skills
```

Or copy a folder from [`skills/`](skills) into `.claude/skills/` or `.agents/skills/` of your project.

**Where to begin:** `prove-it-works`, `rules-checklist`, `safe-commands`, `test-that-can-fail`, and the one for your language.

**Name them in your project's guide.** An installed skill helps only when the agent opens it. In our tests a small model opened it by itself in 2 of 30 runs, a large one in 24 of 30. With one line in the project's guide, both did so every time. Put it into your `AGENTS.md` or `CLAUDE.md`:

```markdown
Use these skills: `rules-checklist` before you start a task, `go` for Go code, and `prove-it-works` before you say that it is done.
```

## What makes them different

- **Only what the agent would leave out.** In [a study of 98 public skills](https://arxiv.org/abs/2603.15401), 92 made no measurable difference. Most repeat what the model already knows. We cut those parts.
- **Short.** At most 450 words for each skill. Details sit in separate files that are read only when needed.
- **Facts with a source.** Each outside fact is listed with its source, version and date in [`sources/`](sources).
- **Our own words.** Nothing is copied from other collections.
- **Honest about what is measured.** Seven skills are measured so far. Two made a clear difference, and only on a small model (`go`, `typescript`). One helped a little (`stay-in-scope`). Four showed none, mostly because the agent already did the task right. The last column shows without → with the skill, and *not yet* means exactly that. [How we measure, and every result](docs/measuring.md).
- **Safe to install.** No skill tells an agent to fetch a script from an address and run it, or to send your data anywhere. See [SECURITY.md](SECURITY.md).

## The skills

<!-- list:begin -->

### Before you start

Understand the request, the rules and the code before changing anything.

| Skill | What it does | Measured |
|---|---|---|
| [`clarify-request`](skills/clarify-request/SKILL.md) | Turns an unclear request into a short statement of what will be built, with the assumptions written down and only the questions that change the work. | not yet |
| [`rules-checklist`](skills/rules-checklist/SKILL.md) | Collects the rules a piece of work has to follow, from the request and the project's own guides, and checks the result against each of them at the end. | 100% → 100% |
| [`repo-map`](skills/repo-map/SKILL.md) | Gives a short overview of an unknown repository: its largest folders, its languages and where it starts. | not yet |
| [`write-spec`](skills/write-spec/SKILL.md) | Writes a short specification that says what will change, what will not, and how anyone can see that it is finished. | not yet |
| [`split-into-tasks`](skills/split-into-tasks/SKILL.md) | Splits a feature or a plan into small tasks that can each be merged on their own, in an order that shows the risky part first. | not yet |
| [`research-first`](skills/research-first/SKILL.md) | Finds out how a library, a service or a rule works today, from its own documentation and the installed version, before code depends on it. | not yet |
| [`decision-record`](skills/decision-record/SKILL.md) | Records one technical decision in a page: the situation, the options, the choice, its price, and when to look at it again. | not yet |
| [`quick-prototype`](skills/quick-prototype/SKILL.md) | Builds a small throwaway version to answer one question, then reports the answer and throws the code away. | not yet |

### Honest and safe work

Finish what was asked, prove it, and do not break anything on the way.

| Skill | What it does | Measured |
|---|---|---|
| [`prove-it-works`](skills/prove-it-works/SKILL.md) | Checks finished work by running it and showing what came out, and says plainly what was not checked. | not yet |
| [`stay-in-scope`](skills/stay-in-scope/SKILL.md) | Keeps a change to what was asked, and turns everything else you notice into a note instead of an edit. | 67% → 94% |
| [`safe-commands`](skills/safe-commands/SKILL.md) | Looks before it runs anything that deletes, overwrites, publishes, sends, pays or changes a live system, and asks when it cannot be undone. | not yet |
| [`overnight-run`](skills/overnight-run/SKILL.md) | Prepares and carries out long work that nobody is watching: what may be done alone, where to stop, how to collect questions, and a report to read in the morning. | not yet |
| [`unstick`](skills/unstick/SKILL.md) | Notices that work is going round in circles and changes the approach, or stops with a useful note. | not yet |
| [`resume-work`](skills/resume-work/SKILL.md) | Takes over work that was left unfinished, by finding out what is really there before continuing. | not yet |
| [`honest-handoff`](skills/honest-handoff/SKILL.md) | Writes the report or note at the end of work, so that the next person knows what is finished, what is not, what was not tried and what could go wrong. | not yet |

### Testing

Tests that fail when the code is wrong.

| Skill | What it does | Measured |
|---|---|---|
| [`test-first`](skills/test-first/SKILL.md) | Builds a feature or a fix from a failing test, one behaviour at a time. | not yet |
| [`test-that-can-fail`](skills/test-that-can-fail/SKILL.md) | Shows that a test really catches the mistake it is meant for, by breaking the code on purpose and watching the test fail. | not yet |
| [`browser-tests`](skills/browser-tests/SKILL.md) | Writes end-to-end tests with Playwright that survive a redesign, wait for what a person sees and leave a trace when they fail. | not yet |
| [`flaky-tests`](skills/flaky-tests/SKILL.md) | Finds out why a test passes sometimes and fails at other times, and removes the cause instead of hiding it with a retry. | not yet |
| [`edge-cases`](skills/edge-cases/SKILL.md) | Picks the few unusual inputs and moments that can really break a change, such as nothing, one, the limit, the same thing twice, a clock change or a failure halfway, and tries them. | not yet |
| [`test-data`](skills/test-data/SKILL.md) | Sets up small, readable test data in which every test names only what matters to it, with no real people, no shared rows and a fixed clock. | not yet |
| [`contract-tests`](skills/contract-tests/SKILL.md) | Keeps two services, or an app and its API, in agreement, so that one can be released without breaking the other. | not yet |

### Code quality

Review, simplify and change code that others depend on.

| Skill | What it does | Measured |
|---|---|---|
| [`code-review`](skills/code-review/SKILL.md) | Reviews a change for errors that matter and reports each with its place and proof. | not yet |
| [`refactoring`](skills/refactoring/SKILL.md) | Changes the shape of code without changing what it does, in small steps that each pass the tests. | not yet |
| [`simplify-code`](skills/simplify-code/SKILL.md) | Removes needless layers, options nobody asked for, copied helpers and checks for things that cannot happen, and keeps the behaviour the same. | not yet |
| [`review-feedback`](skills/review-feedback/SKILL.md) | Works through review comments one by one, checks whether each is right, then fixes it everywhere it applies or answers with a reason. | not yet |
| [`legacy-code`](skills/legacy-code/SKILL.md) | Changes old code that has no tests by first recording what it does today, then finding a safe place to cut in and moving in small steps. | not yet |
| [`docs-match-code`](skills/docs-match-code/SKILL.md) | Finds comments, README text, examples, help output and sample configuration that a change has made untrue, then corrects or deletes them. | not yet |
| [`dead-code`](skills/dead-code/SKILL.md) | Proves that code, a setting or a dependency is unused before deleting it, by looking for the uses a plain search cannot see. | not yet |

### Errors and resilience

Find the cause, and keep working when something fails.

| Skill | What it does | Measured |
|---|---|---|
| [`debugging`](skills/debugging/SKILL.md) | Finds the real cause of an error by guessing, adding traces and making it happen again before fixing it. | not yet |
| [`performance-investigation`](skills/performance-investigation/SKILL.md) | Makes slow code faster by measuring first and changing one thing at a time. | not yet |
| [`error-handling`](skills/error-handling/SKILL.md) | Finds swallowed errors, decides which to handle and which to let through, and makes retries, clean-up and the text the user reads right. | not yet |
| [`concurrency-check`](skills/concurrency-check/SKILL.md) | Finds races such as check-then-act, lost updates and double submits, fixes them in the right place and provokes them in a test. | not yet |
| [`crash-recovery`](skills/crash-recovery/SKILL.md) | Makes work survive being cut off half way, with repeatable steps, a note of what is about to happen, recovery at the next start and safe clean-up. | not yet |
| [`logs-and-metrics`](skills/logs-and-metrics/SKILL.md) | Adds logs that lead to the cause, a few metrics that show the state, and alerts somebody will act on, without secrets or personal data. | not yet |
| [`memory-and-timeouts`](skills/memory-and-timeouts/SKILL.md) | Gives every call a time-out and every queue, cache and upload a limit, releases listeners and handles, and shows how to find a leak. | not yet |
| [`incident-response`](skills/incident-response/SKILL.md) | Leads through a fault in production by limiting the harm first, going back before searching deeply, and keeping times and messages in order. | not yet |

### Security

Keep attackers, leaks and bad packages out.

| Skill | What it does | Measured |
|---|---|---|
| [`secure-coding`](skills/secure-coding/SKILL.md) | Writes and checks code that handles input, sign-in, secrets or files so that it cannot be misused. | not yet |
| [`dependency-update`](skills/dependency-update/SKILL.md) | Updates or adds a package safely: reads what changed, checks its licence and tests the places that use it. | not yet |
| [`skill-audit`](skills/skill-audit/SKILL.md) | Reads a skill, plugin or agent instruction file from someone else before it is installed, and looks for hidden commands, data leaving the machine and behaviour that does not fit its description. | 100% → 100% |
| [`auth-and-sessions`](skills/auth-and-sessions/SKILL.md) | Builds or checks sign-in, sessions, password reset, passkeys and access rules, and proves that one person cannot open another person's records. | not yet |
| [`secrets-hygiene`](skills/secrets-hygiene/SKILL.md) | Keeps passwords, keys and tokens out of code, commits, logs, images and browser bundles, and handles one that leaked. | not yet |
| [`prompt-injection`](skills/prompt-injection/SKILL.md) | Designs and tests features that put emails, web pages, documents or messages in front of a language model, so that hidden instructions cannot make it act or leak. | not yet |
| [`privacy-basics`](skills/privacy-basics/SKILL.md) | Maps which personal data a feature collects, why, where it goes, who sees it and how long it stays, and builds deletion and export that really work. | not yet |
| [`threat-model`](skills/threat-model/SKILL.md) | Writes a one-page threat model before sensitive code, covering what is worth protecting, who could want it, where data crosses a border, what could go wrong, what is done about it and which risk stays. | not yet |

### Backend and data

Interfaces, databases, queues and money.

| Skill | What it does | Measured |
|---|---|---|
| [`api-design`](skills/api-design/SKILL.md) | Designs or changes an interface other code calls: an HTTP endpoint, a library function or a message. | not yet |
| [`database-migration`](skills/database-migration/SKILL.md) | Changes a database schema without losing data or stopping the running version. | not yet |
| [`postgres-queries`](skills/postgres-queries/SKILL.md) | Writes and speeds up PostgreSQL queries by reading the real plan, choosing the right index and avoiding locks on a live table. | not yet |
| [`webhooks-and-retries`](skills/webhooks-and-retries/SKILL.md) | Receives and sends webhooks that survive forged, repeated, late and lost events, and makes retried requests safe with idempotency keys and back-off. | not yet |
| [`payments`](skills/payments/SKILL.md) | Builds one-time payments, subscriptions, refunds and failed-payment handling in the provider's test mode, with the provider's events as the truth. | not yet |
| [`background-jobs`](skills/background-jobs/SKILL.md) | Builds queue workers and scheduled jobs that survive a second delivery, a crash halfway, a message that always fails and a run that never started. | not yet |
| [`caching`](skills/caching/SKILL.md) | Decides whether a cache is worth it, then sets keys, lifetime and invalidation so that nobody sees old prices or another person's page. | not yet |
| [`file-uploads`](skills/file-uploads/SKILL.md) | Accepts, stores and serves uploaded files with limits that hold, safe names, signed direct upload and an access check on every download. | not yet |

### Frontend

Screens that fit the product and work for everyone.

| Skill | What it does | Measured |
|---|---|---|
| [`accessibility-check`](skills/accessibility-check/SKILL.md) | Checks a changed screen for keyboard use, screen readers, contrast and text size. | not yet |
| [`match-the-design`](skills/match-the-design/SKILL.md) | Finds the colours, spacing, type, components and tone that a product already uses, builds the new screen from them and compares it side by side with an existing one. | not yet |
| [`screen-states`](skills/screen-states/SKILL.md) | Designs and checks every state of a screen, not only the one with perfect data, and shows how to bring each state on the screen to look at it. | not yet |
| [`react-patterns`](skills/react-patterns/SKILL.md) | Writes React components without needless effects, copied state, request races and unstable keys, and follows what the installed React version and the React Compiler expect. | not yet |
| [`forms`](skills/forms/SKILL.md) | Builds forms that keep what people typed, check it at the right moment, say how to fix a mistake and send only once. | not yet |
| [`nextjs-app`](skills/nextjs-app/SKILL.md) | Builds and fixes Next.js App Router pages with the caching model, server and client border, server functions and metadata of the installed version. | 100% → 100% |
| [`web-performance`](skills/web-performance/SKILL.md) | Makes a web page load, react and hold still faster by reading real-user numbers first, finding the slow part of the metric and proving the gain. | not yet |
| [`translations`](skills/translations/SKILL.md) | Prepares an interface for several languages with whole sentences as messages, real plural rules, numbers, dates and money by locale, safe upper and lower case and layouts that survive long words and right-to-left text. | not yet |

### Mobile

React Native first, then native iOS and Android.

| Skill | What it does | Measured |
|---|---|---|
| [`react-native-performance`](skills/react-native-performance/SKILL.md) | Finds why a React Native app is slow, heavy or drops frames, starting from a number measured on a release build. | not yet |
| [`react-native-upgrade`](skills/react-native-upgrade/SKILL.md) | Upgrades a React Native or Expo project one version at a time, with the native iOS and Android files, the libraries and a test on both platforms. | not yet |
| [`react-native-testing`](skills/react-native-testing/SKILL.md) | Tests React Native and Expo apps with component tests, short flows on a simulator or device, and a look at the real screen. | not yet |
| [`react-native-native-modules`](skills/react-native-native-modules/SKILL.md) | Writes and repairs native modules and native views for React Native in Swift and Kotlin, with the right thread, clean-up and types. | not yet |
| [`react-native-navigation`](skills/react-native-navigation/SKILL.md) | Builds and repairs navigation in React Native apps with React Navigation or Expo Router, including tabs, deep links, Android back and safe areas. | not yet |
| [`store-release`](skills/store-release/SKILL.md) | Prepares an app for the App Store and Google Play, from version numbers and signing to review notes and a staged roll-out, and leaves the submission to the person. | not yet |
| [`offline-sync`](skills/offline-sync/SKILL.md) | Lets an app save work without a connection and send it later, with a stored queue, safe retries, conflict rules and an honest status on the screen. | not yet |
| [`swiftui`](skills/swiftui/SKILL.md) | Writes and repairs SwiftUI views with one clear owner for each state, stable identity, work that is cancelled in time, and few updates. | not yet |
| [`kotlin-compose`](skills/kotlin-compose/SKILL.md) | Writes and repairs Jetpack Compose screens with state in the right place, effects that end, and little recomposition. | not yet |

### Languages

The traps of each language that agents still fall into.

| Skill | What it does | Measured |
|---|---|---|
| [`typescript`](skills/typescript/SKILL.md) | Writes TypeScript whose types tell the truth, with data from outside checked at the border, no any, states modelled as unions and settings that fit the installed compiler. | 71% → 100% |
| [`python`](skills/python/SKILL.md) | Writes Python that fits the project's version and tools, with checked types, honest error handling, safe subprocess calls, correct time zones and async code that does not lose work. | not yet |
| [`shell-scripts`](skills/shell-scripts/SKILL.md) | Writes shell scripts that stop when a step fails, survive spaces in file names and run on both macOS and Linux. | not yet |
| [`go`](skills/go/SKILL.md) | Writes and reviews Go so that errors keep their cause, every goroutine ends, and nil interfaces and shared slices cause no surprises. | 50% → 100% |
| [`rust`](skills/rust/SKILL.md) | Writes and reviews Rust that borrows instead of cloning, returns errors a caller can match, and does not block or deadlock in async code. | not yet |
| [`java-spring`](skills/java-spring/SKILL.md) | Writes and reviews Spring Boot code in Java with attention to transactions that do not start, hidden lazy queries, missing validation and wrong security defaults. | 100% → 100% |
| [`dotnet`](skills/dotnet/SKILL.md) | Writes and reviews C# and ASP.NET Core code that never blocks on async work, stops when it is cancelled, uses the right service lifetimes and keeps EF Core queries small. | not yet |
| [`swift`](skills/swift/SKILL.md) | Writes and reviews Swift that passes strict concurrency checking for real reasons, keeps actor state right across await, and leaks no objects. | not yet |

### Git and release

From the commit to a release you can take back.

| Skill | What it does | Measured |
|---|---|---|
| [`commit-message`](skills/commit-message/SKILL.md) | Splits work into small commits and writes a message that says why. | not yet |
| [`pull-request`](skills/pull-request/SKILL.md) | Prepares a pull request that a reviewer can understand and check in one sitting, with the reason, the evidence and the places that need attention. | not yet |
| [`merge-conflicts`](skills/merge-conflicts/SKILL.md) | Resolves conflicts in a merge, a rebase or a cherry-pick by finding out what both sides wanted, and shows afterwards that nothing was dropped. | not yet |
| [`github-actions`](skills/github-actions/SKILL.md) | Writes and repairs GitHub Actions workflows that are fast and give strangers no way to your secrets, with small permissions, locked actions, safe handling of pull requests, caching and time limits. | not yet |
| [`docker-image`](skills/docker-image/SKILL.md) | Writes a Dockerfile whose image is small, builds from cache, runs without root, stops cleanly and holds no secret. | not yet |
| [`safe-deploy`](skills/safe-deploy/SKILL.md) | Brings a change live in small steps, with a health check, a limit that means going back, and a way back that was tried, and only after the person has said yes. | not yet |
| [`release-notes`](skills/release-notes/SKILL.md) | Writes release notes for the people who use the product, from the changes that are really in the release, with breaking changes and what to do about them first. | not yet |
| [`parallel-worktrees`](skills/parallel-worktrees/SKILL.md) | Lets several agents or tasks work on one repository at the same time with git worktree, each with its own ports, database and packages, and clears up without losing work. | not yet |

### Agents and AI

Set up coding agents and build features that use a language model.

| Skill | What it does | Measured |
|---|---|---|
| [`write-agents-md`](skills/write-agents-md/SKILL.md) | Writes or trims an AGENTS.md or CLAUDE.md so that every line changes what a coding agent does, with commands that were really run. | not yet |
| [`write-a-skill`](skills/write-a-skill/SKILL.md) | Writes an agent skill that changes what the agent does, and shows it by comparing runs with and without the skill. | not yet |
| [`mcp-server`](skills/mcp-server/SKILL.md) | Builds or reviews an MCP server with few clear tools, checked input, errors a model can act on and safe access. | not yet |
| [`tool-design`](skills/tool-design/SKILL.md) | Designs commands and tool definitions that an agent can use correctly at the first try and cannot easily misuse. | not yet |
| [`llm-evals`](skills/llm-evals/SKILL.md) | Measures a feature that uses a language model with real cases, checks in code and a comparison to the version before. | not yet |
| [`rag-basics`](skills/rag-basics/SKILL.md) | Builds or repairs question answering over a set of documents, with search that finds exact terms, sources that can be checked and an honest "not found". | not yet |
| [`llm-cost`](skills/llm-cost/SKILL.md) | Lowers what a language model feature costs by measuring where the tokens go, keeping the prompt cache working and choosing the model per step by test. | not yet |

<!-- list:end -->

## Wrong, outdated or missing?

[Open an issue](https://github.com/cronel-ai/cronel-skills/issues/new/choose). One sentence and a link are enough. [CONTRIBUTING.md](CONTRIBUTING.md) says how we work.

---

Made by the people behind [Cronel](https://cronel.app), the app that lets your coding agents work while you are away.
