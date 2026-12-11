# Methodology

## Cohort and quality

Use the pinned CornOrb v3 CSV and the authors' partition. Preserve patient codes as strings and reject missing codes, invalid eye laterality, invalid labels, exact duplicates, conflicting same-eye labels, and invalid split/fold membership. Audit patient-group overlaps, class counts, true unique patient-eye counts, and report flagged measurement consistency. Retain all reported values and repeated records, as detailed in the dataset card. Inspect training-only class-stratified histograms, box plots and Spearman correlations. The overall class and missingness counts are descriptive.

## Predictors and leakage

Use cylinder power, Kmax, central/thinnest pachymetry and anterior/posterior asphericity. Exclude the outcome and all identifiers, demographic fields, split/fold, coordinate and axis columns. K1/K2, quantitative anterior/posterior elevation, ISV, IVA, KI and BAD-D are absent from the CSV. The descriptor states that no single numerical threshold or automated index assigned the label. Morphology and the label nevertheless draw on the same device examination, introducing partial incorporation and possible optimism relative to an independent reference standard. No available predictor has been verified as a direct encoding of the label.

## Training and evaluation

Use the exact published 1163/291 record split with 595/149 patient codes and no overlap. Fit each pipeline on training data only. It includes median imputation and standard scaling for the linear and SVM models. Train Logistic Regression (C=1), RBF SVM (C=1, gamma=scale) and Random Forest (200 trees, minimum leaf size 2). Fix seed 42. No hyperparameter search or held-out threshold changes. Preserve but do not use development folds for model selection. Use default model classes for confusion metrics and decision margins or mean positive-class leaf fractions for AUC.

Estimate 95% percentile intervals for ROC-AUC and balanced accuracy from 1000 draws of test patients with replacement, retaining all records of every draw. This captures clustering in test records conditional on the fitted models. Compare point estimates descriptively and avoid significance or superiority claims. Report false negative and false positive record counts, plus cohort-specific summaries. The metric unit is the examination. A patient with several rows contributes several predictions but is resampled as a single cluster. See [experiment configuration](../configs/experiment.json).

## Interpretation

Estimate marginal AUC drops from 30 permutations of each feature on held-out records. This row-level shuffling describes model reliance and can create implausible combinations of correlated measures. Its repeat dispersion measures permutation variability, not a clinical confidence interval. Standardized Logistic Regression coefficients and exact additive score contributions for existing records give complementary views. The reduced-feature experiment and external validation are deferred. SHAP is not required.
