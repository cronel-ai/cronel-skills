---
name: dead-code
description: Proves that code, a setting or a dependency is unused before deleting it, by looking for the uses a plain search cannot see. Use it when you clean up a project, a tool lists unused exports, or you want to remove an old function, endpoint or feature.
license: MIT
metadata:
  version: "1.0"
---

# Dead code

"No search result" means that nobody writes the name out. It does not mean that nobody uses the code. Try to prove that it is alive, and delete it when you fail.

1. **Get candidates from a tool that follows calls**, if the project has one: `knip` for JavaScript and TypeScript, `deadcode -test ./...` for Go, `vulture` for Python, the compiler's own warning in Rust (silent for exported items). A wrong entry point makes live code look dead, so read the tool's configuration first.
2. **Look for each candidate where the tool cannot:**
   - its name in configuration, templates, SQL, shell scripts, CI files and schedules;
   - **parts** of its name: `getattr(self, f"handle_{kind}")`, `icons["icon-" + name]`;
   - use by convention: routes by file name, annotations, signals, migrations, plug-ins, fixtures;
   - its name in stored data: queued jobs, class names in a type column, saved events, feature flags;
   - rare use: year end, restore from a backup, an admin script, an error path.
3. **Only tests call it?** Check its age. Old: delete it together with its tests. New: the wiring was probably forgotten, so the code is unfinished and not dead. Ask.
4. **Can it be reached from outside this repository?** A published package, an HTTP endpoint, a database view, a deep link, an app version people still have installed. No search answers that. Count the calls for one full cycle, month end included, and show the numbers. Then announce the end: an HTTP answer can carry `Deprecation` (RFC 9745) and `Sunset` (RFC 8594) headers.
5. **Delete all of it:** tests, translations, settings, flags, styles, documents and the dependency only it used. Then go back to step 1, because each removal uncovers more. Do not comment code out or rename it to `_unused`; git keeps the old version.
6. **One removal per commit**, so that one mistake can be taken back alone.
7. **Build from a clean state, run all tests and start the program.** Dynamic uses fail when they run, not when they compile.

Stop and ask before you remove anything others can call, and before you drop a column or a table. Git does not bring data back; use the `database-migration` skill.

Done when you can say for each removal where you looked, the program starts and the tests pass. List the candidates you kept, and why.
