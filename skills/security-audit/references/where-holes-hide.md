# Where holes hide

The main path has usually been looked at. These places have not. Take the ones that exist in the project, and mark the others as "not present".

## The other door

- The same action through a second route: a bulk or import endpoint, an old API version, GraphQL next to REST, a mobile endpoint, a command, a job, an internal tool.
- Another method on the same address. `GET` is guarded, `HEAD`, `PUT` or a method override is not.
- Routes that a plugin or framework adds by itself: health, metrics, debug, documentation, an admin panel.
- "Sign in as this customer" for support: who may do it, and is it recorded?

## The second value

- Another id in the body, a list of ids, a filter, a sort field, a file name inside an archive.
- Two parsers that read the same input differently: the proxy and the app, the check and the later use, a repeated parameter or a repeated JSON key.
- A value that was checked and then read again from the request.

## The unhappy path

- `catch` that lets the request go on. A timeout of the permission service that counts as yes.
- A setting that is missing: a default secret, an empty list that means "everybody", a filter that falls away when its value is undefined.
- What is left after half of the work: money taken and nothing written, a file saved before it was refused.

## Twice at the same time

Coupons, one-use links, balances, limits, invitations. Look for "read, decide, write" without a lock or a condition in the write itself.

## Later and elsewhere

- Stored text that is harmless here and shown in the admin page, an email, a PDF, a CSV opened as a spreadsheet, a log viewer or a language model.
- Jobs that run with the rights of the service and believe what the queue says.
- Webhooks that act before the signature is checked, or accept the same event for ever.
- Signed links and tokens without an end, or that still work after the person was removed.

## Around the code

- Settings of production that differ from the ones you read: debug mode, open storage, allowed origins, default accounts.
- CI: who can start a workflow, and which secrets does it hold?
- Secrets in the history, in the bundle that browsers download, and in container images.
- Settings of editors and agents in the repository that start commands.

## Finding the one that differs

Do not trust your eye with forty routes. List them with the framework's own command or a search, put the check next to each, and look at the lines without one:

```sh
# example for an Express-like project; adapt both patterns
grep -rnE "router\.(get|post|put|patch|delete)\(" src | grep -v "requireAccount"
```

Then open every line that is left. Some are public on purpose; let the person confirm those.
