# Diagrams in documents

A diagram looks certain. A wrong arrow is believed longer than a wrong sentence, because nobody reads it line by line.

## Is it a diagram?

- Things with the same properties: a table. Steps without a branch: a numbered list. One connection: a sentence.
- A diagram is worth it when several things are connected in several ways: who calls whom, which states follow each other, where a request can fail.
- Keep it small. More than about nine boxes usually hold two questions; draw two diagrams, each with its question as the title.

## Every arrow has a place in the code

Before you draw, make a list, and leave it in the pull request:

```
web -> api        src/lib/client.ts:14     HTTPS, JSON
api -> queue      src/jobs/enqueue.ts:31   only when the order is paid
worker -> email   not found                -> leave it out, or mark it "planned"
```

- Search for the caller. A name in a configuration file or an old document is not proof.
- One arrow has one meaning, "calls" or "sends data to". Say which, and do not mix them.
- Write what goes over the arrow, not "uses".
- Draw the way it fails if there is one: the queue for failed jobs, the refusal, the timeout.
- When you change code, search the documents for the names of the boxes as well. Old diagrams are found that way.

## Mermaid

It stays in the text and shows up in a diff, so prefer it when the place where it is read can draw it. If the project uses something else, stay with that.

| You write | What happens | Write |
|---|---|---|
| `check --> end` in a flowchart | `end` closes a subgraph: error | `finish[end]`, or `End` |
| `A---oB`, `A---xB` | The line gets a circle or a cross, and the box is called B | A space: `A --- oB` |
| `A[save (draft)]` | Brackets have a meaning of their own: error | `A["save (draft)"]` |
| `A->>B: save; close` in a sequence diagram | `;` ends the line: error | `save#59; close` |
| A double quote inside a label | Ends the label | `#quot;` |

**Which version draws it?** GitHub, a documentation site and your editor each have their own. Version 13 came out on 16 December 2026, so many places still use an older one. To see it, put this where the diagram will be read:

````
```mermaid
info
```
````

If you move a project to 13:

- Markdown in a label is read only in quotes with backticks: ``A["`**paid** order`"]``. A few types, such as state and mindmap, still read it everywhere.
- Icons, formulas, HTML labels, click functions and the ELK layout are separate packages now. Without them the diagram still appears, but simpler, and `result.warnings` says what was left out.
- Imported from npm, it no longer draws by itself when the page loads. Call `mermaid.run()`.
- The colours and the shape of the lines are new. Pictures in tests will differ.

## Look at it

A diagram without a syntax error can still be unreadable. Open it where people will read it:

1. Can every label be read without zooming, in light and in dark? Colours you set yourself often fail in one of them.
2. Do two arrows lie on top of each other, or does one run through a box? Change the order or the direction (`LR`, `TD`). After two tries, split the diagram.
3. Does each arrow point the way your list says?

Put one or two sentences below it that say what it shows. They help people who cannot see it, and they are what a search finds.

If you cannot see it drawn, say so in your answer.
