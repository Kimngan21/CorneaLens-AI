# CorneaLens AI experimental results

All models were fit on the same 1,163 training records and evaluated on the same 291 held-out examination records from 149 test patients. The positive class is adjudicated keratoconus (113 records). The test partition also includes 178 adjudicated normal records. Patient overlap was zero.

| Model | Accuracy | Balanced accuracy | Precision | Sensitivity | Specificity | F1 | ROC-AUC [95% interval] | FN | FP |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| Logistic Regression | .9347 | .9159 | 1.0000 | .8319 | 1.0000 | .9082 | .9862 [.9656, .9986] | 19 | 0 |
| Support Vector Machine | .9519 | .9381 | 1.0000 | .8761 | 1.0000 | .9340 | .9928 [.9788, .9999] | 14 | 0 |
| Random Forest | .9691 | .9602 | 1.0000 | .9204 | 1.0000 | .9585 | .9991 [.9971, .9999] | 9 | 0 |

Intervals use 1,000 valid percentile bootstrap resamples of patients, conditional on the models fitted once. There were no significance tests or optimized thresholds. Default rules yielded no false positives among these 178 normal records. The finite cohort does not establish perfect specificity.

## Error analysis

| Group | Exam records | Patients with misses | Median Kmax (D) | Median thinnest pachymetry (µm) | Median cylinder (D) |
| --- | ---: | ---: | ---: | ---: | ---: |
| All held-out positive records | 113 | — | 51.4 | 448.0 | −4.4 |
| Logistic Regression misses | 19 | 17 | 46.8 | 489.0 | −1.9 |
| SVM misses | 14 | 14 | 46.3 | 497.5 | −2.3 |
| Random Forest misses | 9 | 9 | 46.5 | 506.0 | −2.5 |

The false-negative groups have lower median Kmax, thicker thinnest measurements and cylinder readings closer to zero than all positive records. These summaries are descriptive. They do not assign severity or establish an independent mechanism. There are no false-positive records for a feature-pattern comparison. Row-level errors can be joined to an independently acquired source CSV using zero-based source row numbers.

## Feature interpretation

Shuffling thinnest pachymetry caused the largest mean ROC-AUC drop for each model: 0.2196 for Logistic Regression, 0.1710 for SVM and 0.0334 for Random Forest. The standardized logistic coefficient for thinnest pachymetry was −3.547. Training Spearman correlation between central and thinnest pachymetry was 0.962. Correlated predictors can substitute for each other or produce unusual combinations after shuffling. Coefficients describe a conditional model fit and the relative drops have no causal or clinical interpretation.

## Outputs

- [Metrics with intervals and counts](metrics.json)
- [Predictions](predictions.csv) and [error analysis](error_analysis.csv)
- [Feature importance](feature_importance.csv) and [feature plot](figures/feature_importance.png)
- [ROC curves](figures/roc_curves.png) and [confusion matrices](figures/confusion_matrices.png)
- [Published split encoded by row number](split_assignments.csv) and [dataset card](../data/dataset_card.md)
