| Claim | Source | Version | Checked |
|---|---|---|---|
| Split first, never fit on test data, use a pipeline | https://scikit-learn.org/stable/common_pitfalls.html | 1.10 | 2026-12-31 |
| Splits by group and time; no shuffling by default | https://scikit-learn.org/stable/modules/cross_validation.html, https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.cross_val_score.html, https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.TimeSeriesSplit.html | 1.10 | 2026-12-31 |
| Encoding by the mean of the answer, in folds | https://scikit-learn.org/stable/modules/generated/sklearn.preprocessing.TargetEncoder.html | 1.10 | 2026-12-31 |
| Choosing the threshold; checking probabilities | https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.TunedThresholdClassifierCV.html, https://scikit-learn.org/stable/modules/generated/sklearn.calibration.calibration_curve.html | 1.10 | 2026-12-31 |
| Saved models can run code and are tied to a version | https://scikit-learn.org/stable/model_persistence.html | 1.10 | 2026-12-31 |
| `eval()` and no-grad are two things | https://docs.pytorch.org/docs/2.16/notes/autograd.html | 2.16 | 2026-12-31 |
| `CrossEntropyLoss` takes raw values, ignores -100 | https://docs.pytorch.org/docs/2.16/generated/torch.nn.CrossEntropyLoss.html | 2.16 | 2026-12-31 |
| `set_epoch` before each epoch | https://docs.pytorch.org/docs/2.16/utils/data.html | 2.16 | 2026-12-31 |
| Several workers repeat an `IterableDataset` | https://docs.pytorch.org/docs/2.16/utils/data.html | 2.16 | 2026-12-31 |
| Mixed precision: unscale before clipping, collecting gradients, new names | https://docs.pytorch.org/docs/2.16/amp.html, https://docs.pytorch.org/docs/2.16/notes/amp_examples.html | 2.16 | 2026-12-31 |
| Scheduler after the optimizer | https://docs.pytorch.org/docs/2.16/optim.html | 2.16 | 2026-12-31 |
| Adding up the loss keeps the graph | https://docs.pytorch.org/docs/2.16/notes/faq.html | 2.16 | 2026-12-31 |
| Layers in a plain list are not registered | https://docs.pytorch.org/docs/2.16/generated/torch.nn.ModuleList.html | 2.16 | 2026-12-31 |
| No promise of equal results between versions or devices | https://docs.pytorch.org/docs/2.16/notes/randomness.html | 2.16 | 2026-12-31 |
| `weights_only=True`; what to save to go on | https://docs.pytorch.org/docs/2.16/generated/torch.load.html, https://docs.pytorch.org/tutorials/beginner/saving_loading_models.html | 2.16 | 2026-12-31 |
| The collator hides all padding tokens from the loss | https://github.com/huggingface/transformers/blob/v5.27.1/src/transformers/data/data_collator.py | 5.27.1 | 2026-12-31 |
| Start tokens twice; the generation prompt | https://huggingface.co/docs/transformers/main/en/chat_templating | main | 2026-12-31 |
| Version 5: dictionary from the chat template, `dtype` from the file | https://github.com/huggingface/transformers/blob/main/MIGRATION_GUIDE_V5.md | 5 | 2026-12-31 |
| `processing_class` in the `Trainer` | https://github.com/huggingface/transformers/blob/v5.27.1/src/transformers/trainer.py | 5.27.1 | 2026-12-31 |
| TRL: length limit, learning only answers, `float32` | https://huggingface.co/docs/trl/main/en/sft_trainer | main, 1.21 | 2026-12-31 |

The checks before a long run, the numbers of examples and cases, and the advice on when to fine-tune are our judgement. Nothing was run: the libraries were not installed on the machine.
