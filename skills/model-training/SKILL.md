---
name: model-training
description: Trains and fine-tunes machine learning models so that the reported score is real, with clean splits, a baseline, a correct training loop and runs that can be repeated. Use it when you write or repair training or evaluation code with scikit-learn, PyTorch or Transformers, or when a model scores very well in tests and badly in use.
license: MIT
metadata:
  version: "1.0"
---

# Model training

Training code with a mistake still trains. The loss goes down, the score looks fine, and the model learned from the answers or was measured in the wrong mode.

1. **Ask what the prediction is for:** what is known at that moment, and which mistake costs more. A column that is filled in only after the outcome must not be an input.
2. **Set up a baseline first:** the most frequent class, the last value, a simple rule, a small standard model. Without it, "92%" says nothing.
3. **Split before anything learns from the data.** Scaling, filling gaps, choosing columns and resampling are learning too:
   ```python
   # wrong: the scaler has seen the test rows
   X = StandardScaler().fit_transform(X)
   X_train, X_test, y_train, y_test = train_test_split(X, y)
   # right
   X_train, X_test, y_train, y_test = train_test_split(X, y, random_state=0)
   model = make_pipeline(StandardScaler(), LogisticRegression()).fit(X_train, y_train)
   ```
4. **Split the way it will be used.** Rows of the same person, device or document go to one side. If you predict the future, train on the past and test on what came later. Look for duplicates across the split.
5. **Three parts, not two.** Choose settings, threshold and the moment to stop on the validation part. Use the test part once, at the end.
6. **Prove the loop before the long run.** The model must learn 20 examples nearly by heart; if it cannot, the code is wrong. With shuffled labels the validation score must fall to the baseline; if it does not, something leaks. Read ten inputs as the model gets them, after all processing.
7. **Measure in the right mode.** `model.eval()` and `torch.no_grad()` are two things, and you need both.
8. **Look at more than one number:** the score per group and class, the spread over several seeds, and thirty wrong cases. A gain smaller than the spread is no gain.

Before you write or change a PyTorch loop, read `references/pytorch.md`. Before you fine-tune a language model, read `references/language-models.md`. For splits by person or time and for rare classes, read `references/splits-and-scores.md`.

Keep with each result: code version, data version, settings, seeds, library versions. Ask before a run that costs money or blocks a shared machine, and say how long it will take after measuring some steps. Do not load model files from unknown sources; some formats run code.

Done when the model beats the baseline on data it never touched, a second run gives a score within the spread, and you can say where it fails.
