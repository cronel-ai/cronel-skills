---
name: tool-design
description: Designs commands and tool definitions that an agent can use correctly at the first try and cannot easily misuse. Use it when you write a command line tool, a script or a function that agents will call, or when an agent keeps passing wrong arguments or repeats a call.
license: MIT
metadata:
  version: "1.1"
---

# Tool design

An agent reads the help, guesses, runs the command, and then acts on the output. A dangerous default will be hit sooner or later.

1. **Write down the calls before the code.** Take three real tasks and write the exact calls that should solve them. Calls that always come together become one command.
2. **Make wrong calls impossible, then make them loud.**
   ```
   Weak:   set_light(on: bool, off: bool)    delete(id)
   Better: set_light(state: "on" | "off")    delete_draft(draft_id)
   ```
   Refuse unknown flags and unknown fields; do not ignore them. Do not ask for what the program already knows.
3. **The harmless call is the default.** Without arguments, print help or a status. A command that changes much shows its plan first: `--dry-run`, or the plan as the default and `--apply` to do it. The plan names the targets and the number: "would delete 312 files in build/". Deleting needs the exact name; no "all" by default.
4. **Never wait for a key.** Without a terminal, a question hangs the agent. Stop with an error that names the flag to use. No pager, no colours, no moving output.
5. **Let a second run be safe.** "Already exists, nothing changed" is a success. When a call creates or pays something, take an idempotency key, since an agent calls again when no answer comes. After a time-out say "unknown whether it happened" and how to look it up.
6. **Print the result, then the next step.** Data goes to stdout, messages to stderr, and `--json` gives a stable form. Exit with 0 only when it worked: agents and CI trust that number.
   ```
   Created draft invoice INV-104 for Example Ltd (3 lines).
   Next: invoice send INV-104   or   invoice show INV-104
   ```
7. **Keep the output short.** Ten lines and "240 more, use --status failed to narrow" beat 250 lines. Write long logs to a file and print its path.
8. **An error says what was wrong, what was expected and what to do.** "Unknown region eu-1. Known: eu-west, us-east." Say what was changed: nothing, all, or which half.
9. **Describe it for a stranger:** what it does, when to use something else, each argument with format and example, what it changes. Two tools with similar names need a sentence on the difference.

**Try it:** give an agent only the help text and the three tasks. Each wrong call is a fault in the design. Change the name, the argument or the message, not the agent's instructions.

Done when the tasks work without extra explanation, a second run changes nothing, and a wrong argument gives an error that leads to the right call.
