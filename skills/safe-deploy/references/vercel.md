# Vercel: stage, promote, go back

Checked on 31 December 2026. Look at `vercel --version` and the project's settings first.

## A preview is not what goes live

Promoting a preview builds it again, with the variables of production. What you tested is not the build that people get. To test the real one:

```sh
vercel --prod --skip-domain          # builds for production, leaves your own domains alone
# run the checks against the address it prints
vercel promote <that address>        # only with the agreed yes; no second build
```

- The staged build uses the production variables. Your tests can change real data.
- `--skip-domain` protects your own domains only. The address `<project>-<team>.vercel.app` already points to the staged build.
- If every push to the main branch goes live by itself, the yes has to come before the merge. The setting is called "Auto-assign Custom Production Domains".

## Going back

`vercel rollback` moves the domains to an older deployment, without a build. That is quick, but:

- The old build keeps the old values of the variables. A key that has been replaced since then no longer works.
- Scheduled jobs go back to the old definitions too.
- The database stays as it is.
- **Afterwards, new pushes no longer go live by themselves.** This stays so until you promote a deployment. Tell the person, otherwise the repair is merged and nobody gets it.
- On the Hobby plan you can go back one deployment only.

## While both versions run

- Pages that are open belong to the old version and call the new functions. Keep interfaces compatible for at least one release.
- Promoting does not end the old deployment. Running functions finish, and its own address stays reachable.
- A changed variable takes effect with the next deployment, not at once.
- A scheduled job can be started twice, or start while the last one is still running. Write it so that a second run does no harm.
