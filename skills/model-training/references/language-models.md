# Fine-tuning a language model

Checked with Transformers 5.27 and TRL 1.21 (December 2026). Both change quickly: print the versions, and read the documentation of exactly those.

## First ask whether you need it

A better prompt, examples, or looking things up in documents solve most tasks sooner and are easier to change. Fine-tuning helps with a fixed form, a tone, a narrow task on a small model, or cost at large volume. It is a poor way to teach facts. Measure the unchanged model with a good prompt first; that is the baseline.

## Look at what the model sees

Most failures here are in the text, not in the settings. Before each run, decode one finished batch and look:

```python
b = next(iter(trainer.get_train_dataloader()))
ids, lab = b["input_ids"][0], b["labels"][0]
print(tokenizer.decode(ids))
print(tokenizer.decode(ids[lab != -100]))   # only this is learned
```

Ask: Is the chat format that of this model? Is there one start token, not two? Is the end token in the learned part? Is the end of long examples still there? Is only the answer learned, if that is what you want?

## Silent mistakes

| Mistake | Effect | Instead |
|---|---|---|
| `pad_token = eos_token` with `DataCollatorForLanguageModeling` of Transformers | It hides all padding tokens from learning, so the end token too. The model never stops talking | A padding token of its own |
| `apply_chat_template(tokenize=False)`, then the tokenizer | Start tokens twice | `add_special_tokens=False` in the second step, or let the first one tokenize |
| `add_generation_prompt=True` in training data | An empty beginning of an answer at the end | `False` for training, `True` for answering |
| Another format in use than in training | Much worse answers, no error | Save the tokenizer with its template beside the model |
| `max_length` left at 1024 in TRL's `SFTConfig` | Longer examples lose their end, often the answer | Count the lengths first, then set it |
| Conversations with the default settings of `SFTTrainer` | It learns the questions as well | `assistant_only_loss=True`; the template must mark the answers with `{% generation %}`. Or data with `prompt` and `completion` |
| No `dtype` given | Transformers takes that of the file; TRL takes `float32` when it loads the model by name | Say it openly |

In Transformers 5, `apply_chat_template` returns a dictionary with `input_ids`, no longer the ids alone, and the `Trainer` takes `processing_class` where it took `tokenizer`.

## Data

- A few checked examples help more than many unchecked ones. Read a hundred yourself.
- Remove duplicates, also near ones, before the split. Keep the test questions out of the training data word for word and in meaning.
- Include cases where the right answer is "I do not know" or a refusal, in the share you want to see later.
- Personal data and secrets can come out again word for word. Take them out before.
- Look at the licence of the model and of the data. Texts written by another provider's model can be forbidden for training by its terms. That is a question for the person.

## The run

- Start with adapters (LoRA) before you train all weights: cheaper, and simple to take back.
- Ten steps first, then the whole run. Watch the loss on the validation part; when it rises while the other falls, stop.
- Save some answers to fixed questions at each evaluation. They show trouble sooner than the loss.

## Measuring

The loss is not the goal. Compare with the unchanged model on your own task, with the same questions and settings, as in the `llm-evals` skill. Look also at what it could do before: other questions, other languages, refusals. A model that got better at one thing often got worse at another.
