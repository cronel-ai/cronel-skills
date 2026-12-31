# Splits and scores

Checked with scikit-learn 1.10 (December 2026).

## Which split

| Data | Split |
|---|---|
| Independent rows | `train_test_split(..., stratify=y)`; `StratifiedKFold` |
| Several rows per person, device, document | `GroupKFold`, `StratifiedGroupKFold`, `GroupShuffleSplit` with `groups=` |
| Prediction of the future | `TimeSeriesSplit(gap=…)`; never a random split |
| Both | Cut by time, then remove persons that are on both sides, if new persons are what you expect in use |

A `gap` is needed when the inputs look back or the answer looks ahead. If you predict the next 7 days, the last 7 days before the test part know a piece of it.

`cross_val_score` with a number for `cv` does not shuffle and does not know about groups. Sorted data gives strange folds.

## Where the answers leak in

- A step before the split: scaling, filling gaps, choosing columns, word lists, embeddings trained on everything, making new examples of a rare class. Put it all into the `Pipeline`, and the pipeline into the cross-validation.
- The mean of the answer per category as an input, computed with the row itself. `TargetEncoder` in scikit-learn does it in folds with `fit_transform`.
- Columns from the future: status, end date, number of reminders, "last changed".
- An id or a file name that follows the order in which the cases were collected.
- The same picture, text or person twice, slightly changed.

A score that is much better than expected is a leak until you have looked. Remove the strongest column and see what is left.

## Which number

- With rare classes, accuracy is useless: "never" is right in 99 of 100. Take precision and recall for the rare class, or the area under the precision-recall curve.
- The threshold 0.5 is a habit, not a law. Choose it by what each mistake costs, on the validation part. `TunedThresholdClassifierCV` does it with cross-validation.
- If the number is read as a probability, check that 80% comes true in 80 of 100 cases (`calibration_curve`). Resampling and class weights shift it.
- For amounts, give the mean absolute error in the unit people know, and the error for the large cases on their own.
- Compare two models on the same rows, case by case.

## How sure

Repeat with several seeds or folds and give the mean and the spread. The folds share training data, so the spread is too small rather than too large. With a hundred test cases, a difference of two points means nothing.

Each look at the test part uses it up. After ten attempts chosen by the test score, that score is a training score.

## After the release

Save the pipeline as one object, so that the same steps run in training and in use. Record inputs and predictions in use, and compare their distribution with the training data. Decide beforehand what triggers new training. Files made with `pickle` or `joblib` run code when loaded, and are not meant for another version of the library.
