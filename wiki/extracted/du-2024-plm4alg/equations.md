# Equations — du-2024-plm4alg

Four display equations, all on p. 4, none numbered in the source. They define the evaluation metrics,
introduced by: "These parameters were calculated based on the number of true positive (TP), false
positive (FP), false negative (FN), and true negative (TN), according to the following equations"
(§Model Evaluation, p. 4).

- read_via: `visual` (300+ dpi render of the left column of p. 4). The text layer returns the
  operators detached from their operands (`=`, `+`, `×`, `*` on separate lines), so the equations
  were transcribed from the rendering.

## Accuracy

$$ \mathrm{ACC} = \frac{\mathrm{TP} + \mathrm{TN}}{\mathrm{TP} + \mathrm{TN} + \mathrm{FP} + \mathrm{FN}} \times 100 $$

## Sensitivity

$$ \mathrm{Sn} = \frac{\mathrm{TP}}{\mathrm{TP} + \mathrm{FN}} \times 100 $$

## Specificity

$$ \mathrm{Sp} = \frac{\mathrm{TN}}{\mathrm{TN} + \mathrm{FP}} \times 100 $$

## Matthews correlation coefficient

Transcribed exactly as printed, including the last factor of the denominator:

$$ \mathrm{MCC} = \frac{(\mathrm{TP}^{*}\mathrm{TN}) - (\mathrm{FN}^{*}\mathrm{FP})}{\sqrt{(\mathrm{TP} + \mathrm{FN})^{*}(\mathrm{TN} + \mathrm{FP})^{*}(\mathrm{TP} + \mathrm{FP})^{*}(\mathrm{TN}^{*}\mathrm{FN})}} $$

**The printed last factor is `(TN*FN)`, a product, where the other three factors are sums and the
standard definition of MCC has `(TN + FN)` there.** Recorded as item 1 of `gaps.md`; the expression
is kept as printed rather than corrected.

## Symbols

| Symbol | Definition as given |
|---|---|
| TP | true positive ("the number of true positive (TP)", §Model Evaluation, p. 4) |
| FP | false positive |
| FN | false negative |
| TN | true negative |
| ACC | accuracy, as a percentage |
| Sn | sensitivity, as a percentage |
| Sp | specificity, as a percentage |
| MCC | Matthews correlation coefficient (dimensionless, −1 to 1; the range is not stated in the source) |

## AUC

Defined in prose rather than as an equation: "The AUC is calculated using the sklearn 'roc_auc_score'
function through the portability distribution of the model prediction in the test data set"
(§Model Evaluation, p. 4). The word "portability" is as printed; "probability" appears to be meant
(`gaps.md` item 2).
