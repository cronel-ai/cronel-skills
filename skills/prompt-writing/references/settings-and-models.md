# Settings, and moving to another model

Read on 2026-12-31 in the documentation of Anthropic (Claude), OpenAI (GPT) and Google (Gemini). Look at the page of your model; this ages within months.

## Settings that no longer do what you remember

| You want | Old way | Now |
|---|---|---|
| The same answer each time | `temperature = 0` | Claude: refused with 400 from API version 2026-10-21, and by newer models before that. GPT: reasoning models can refuse it. Gemini: newer models ignore it without a word. It never was a guarantee. Test with several runs. |
| A fixed beginning, such as `{` | Write the start of the answer yourself | Claude: refused after 4.5. Use structured output, or ask for a direct answer and check it. |
| More or less thinking | A number of thinking tokens, "think harder" | A setting for effort or reasoning level. Claude refuses `budget_tokens` from 4.7. |
| Short answers | A low limit on output tokens | The limit cuts, it does not shorten, and reasoning counts against it. Describe the length: "at most three sentences". |

Take these settings out of old code as well as out of the prompt. A library may add them for you, so look at the request it sends.

## Structured output

- It guarantees the form, not the truth. A model that has to fill in a field fills it. Allow null or "not stated", and say when to use it.
- A refusal or a cut-off answer does not follow the schema. Read the reason for stopping first.
- Each provider supports a part of JSON Schema only. Limits such as a minimum or a maximum length may be dropped, so check them in code.
- If the model should give a reason and a verdict, put the reason first in the schema. For a model that reasons before it answers, that matters less.

## Order

Claude and Gemini both advise: long documents first, then the instruction and the question. Anthropic reports up to 30% better answers in its tests with many documents. Prompt caching wants the same: what never changes comes first, what changes comes last.

Put the date, the user's name and other changing facts near the end, not into the first line.

## Moving a prompt to another model

1. Run the old prompt unchanged on your cases with the new model. Often it is good enough.
2. Write down what is different: length, form, tools called too often or too rarely, more or fewer questions back.
3. Take out crutches for the old model, one at a time: "take a deep breath", threats, the same rule three times, "always use the tool", steps for thinking, "check your answer twice". Run the cases after each.
4. Add a sentence only for a difference you saw, and only for this model.
5. Compare cost and time too, with the effort setting you will use in production.
6. Pin the exact version. A name that always points to the newest changes under you.

## Typical complaints and where to look

| Complaint | Look first at |
|---|---|
| "It ignores the rule" | A rule that says the opposite; an example that breaks it; the rule stands in the middle of a long text |
| "It invents things" | Was the fact in the request at all? Is "not stated" allowed? |
| "It uses the tool all the time" | Loud words in the prompt or in the tool's description |
| "It never uses the tool" | The description says what the tool is, not when to use it |
| "It answers in the wrong language" | Say which decides: the user's message, the account, the document |
| "It worked yesterday" | A model name without a version; changed data; one lucky run |
| "Too long" | Examples that are long; "be thorough" somewhere; no reader named |

## Instructions from several places

System prompt, developer rules, tool descriptions, examples, retrieved text and the person all speak at once. Say which one wins, and keep each rule in one place. When a rule stands in the prompt and in a tool description, the two drift apart.
