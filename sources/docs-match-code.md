Where the emphasis comes from: our own reviews of work done by coding agents. A recurring finding was: a comment or document that no longer matched the code.

| Claim | Source | Version | Checked |
|---|---|---|---|
| An `Example` function without an output comment is compiled and not run | https://pkg.go.dev/testing | 1.27 | 2026-12-31 |
| `ignore` skips a doc block; `no_run` compiles it without running it | https://doc.rust-lang.org/rustdoc/write-documentation/documentation-tests.html | current | 2026-12-31 |
| `python -m doctest file` runs the examples in a text file; a closing fence is read as expected output unless an empty line comes before it | https://docs.python.org/3/library/doctest.html, and run on 3.14 | 3.14 | 2026-12-31 |
| `git grep --untracked` also searches files not yet added | https://git-scm.com/docs/git-grep | current | 2026-12-31 |
| Mermaid: `end`, `A---oB`, brackets, quotes and `;` in labels, Markdown labels, `info` | https://mermaid.js.org/syntax/flowchart.html , https://mermaid.js.org/syntax/sequenceDiagram.html , and each line tried with 13.0.0 in Chromium 160 | 13.0.0 | 2026-12-31 |
| Mermaid 13: Markdown only in quoted backticks except for a few types; separate packages; warnings; no start by itself from npm; new colours and lines | https://mermaid.js.org/config/migration.html | 13.0.0 | 2026-12-31 |
| Release date of Mermaid 13 | https://github.com/mermaid-js/mermaid/releases | 13.0.0 of 2026-12-16 | 2026-12-31 |
| GitHub draws Mermaid with its own version; `info` shows it | https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/creating-diagrams | current | 2026-12-31 |

The limit of about nine boxes is our own rule of thumb.
