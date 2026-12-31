---
name: decision-record
description: "Records one technical decision in a page: the situation, the options, the choice, its price, and when to look at it again. Use it when you choose between approaches that are hard to change later, reverse an earlier decision, or are asked why something was done this way."
license: MIT
metadata:
  version: "1.1"
---

# Decision record

The code shows what was chosen. It cannot show what was rejected and why, so the next person tries it again.

1. **Is it worth a record?** Yes, if it is costly to undo, affects more than one part, or somebody will ask "why not the obvious way?". A choice that one edit can reverse needs only a comment.
2. **Look for earlier records** (`docs/decisions`, `docs/adr`, or search for "decision"). Follow their form and place. If one already covers this, you are changing it: write a new one, and mark the old one as replaced, with a link. Do not rewrite or delete the old text.
3. **Write one page:**
   - **Title:** the decision itself, as a sentence. "Orders are stored in PostgreSQL", not "Database".
   - **Date, state, and who decided.** If a person has not agreed yet, the state is *proposed*. Do not write *accepted* for them. Agreed is not built: say which of the two it is.
   - **Situation:** the facts and limits that forced a choice. With numbers, and where they come from.
   - **Options:** at least two that were real, each with the reason it won or lost. "Do nothing" is often one of them.
   - **Decision:** what is done from now on, precise enough to check code against it.
   - **Price:** what gets worse or harder. A record without this part is an advertisement.
   - **Look again when:** the event or the number that would make this wrong.
4. **Look whether the code follows it.** When you rely on an older record, check it against the code first. If they differ, tell the person; do not quietly correct either one.
5. **Separate fact from belief.** Link what was measured or read. Mark the rest as an assumption.
6. **Connect it.** Put the link where someone will need it: next to the code that looks strange because of it, and in the list of records. The list shows which ones are in force, so that nobody has to read the replaced ones.

Done when a new member of the team could read it in three minutes and either follow the decision or know exactly what has to change before it may be questioned.
