# What the providers ask for

Read on 2026-12-31 in the documentation of Anthropic (Claude), OpenAI (GPT) and Google (Gemini). It changes every few months. Open the page for your model before you rely on a line here.

## The same everywhere

- A tool call carries an id. The result has to name the same id.
- The model may ask for several tools in one answer. Independent reads can run side by side; things with an effect run in order.
- Reasoning comes back as a block, an item or a step, often with an empty text and a signature. The signature is the content. Do not filter it out.
- Keep history append-only. Shorten a long tool result *before* you send it the first time.
- Pin the exact model version, and log it.

## Claude, Messages API

| Topic | Rule |
|---|---|
| Results | All `tool_result` blocks in one user message, before any text. A missing one gives 400. |
| Text after results | Text of your own there teaches the model to end its turn, and you get empty answers. Add only words the person really typed meanwhile. |
| Failed or skipped call | `is_error: true` with a short reason |
| `stop_reason` | `end_turn`, `tool_use`, `max_tokens`, `stop_sequence`, `pause_turn`, `refusal`, `model_context_window_exceeded`, and newer ones |
| `pause_turn` | Send the answer back unchanged with the same tools and no new user message |
| `refusal` | Arrives with HTTP 200. The content may be empty |
| Changed history | With models that keep their thinking (5.5 and later, Fable 5.1 and later) an edit of the system prompt, the tools or an old message can give 400 "bound to a different conversation" |
| New rule in the middle | A message with the role `system` after the newest user message, on models that take it |
| No longer accepted | `temperature`, `top_p` and `top_k` from API version 2026-10-21; `budget_tokens` from 4.7; an answer begun for the model, after 4.5 |

## GPT, Responses API

| Topic | Rule |
|---|---|
| Interface | Some models offer function calling only here, not in Chat Completions. Look at the model's page |
| Results | One `function_call_output` per call, with its `call_id` |
| State | `previous_response_id`, or send all output items back in their order, reasoning items too |
| Cut off | `status: "incomplete"` with the reason, `max_output_tokens` for example. It can come before any visible text, and it is billed |
| Refusal | A content part of the type `refusal` |
| Changed history | Newer models drop the reasoning that follows a change. `input_transformations` in the response lists what was dropped |
| New rule in the middle | A new `developer` message at the end; `additional_tools` for more tools |
| Reading the answer | The first output item is not always the text. Go through the items by type |
| `phase` | Send it back as it came. Without it, a remark before a tool call can pass for the final answer |

## Gemini, Interactions API

| Topic | Rule |
|---|---|
| State | With `store: true` and `previous_interaction_id` the server keeps it |
| Without stored state | Send all `thought` steps back exactly as received |
| Older interface | In `generateContent`, signatures hang on single parts; the SDK handles them, your own code has to keep them |
| Sampling | Newer models ignore `temperature`, `top_p` and `top_k` without a word |

## Finding a fault

1. Log the complete request and answer, without secrets.
2. A 400 after some turns: compare this request with the one before. All old parts have to be the same. Usual causes are a date in the system prompt, a tool list in changing order, a store that drops unknown fields, a stream reader that skips empty blocks, or a new release with another prompt.
3. An empty answer: look at the stop reason, then for text after a tool result.
4. An early end: look for a branch that treats "cut off" or "paused" as finished.
