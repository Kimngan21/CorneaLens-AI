# An Explainable Machine Learning Approach for Keratoconus Classification Using Corneal Morphological Features

## Abstract

This protocol compares three lightweight classifiers against clinically adjudicated normal and keratoconus examination labels from CornOrb v3. It uses fixed patient-disjoint partitions, identical morphological features, and held-out evaluation with patient-cluster uncertainty estimates. Global permutation importance and standardized logistic coefficients support descriptive interpretation. The planned contribution is a reproducible benchmark and teaching dashboard.

## Background and problem

Irregular curvature and thinning motivate using quantitative morphology in keratoconus research. Existing comparisons and reviews show promise alongside substantial differences in devices, disease definitions and validation design. A useful replication objective is to make the data lineage, common evaluation conditions and interpretation assumptions inspectable.

## Research questions and design

Compare Logistic Regression, RBF SVM and Random Forest on the same predefined test partition. Estimate which of six measurements the models rely on. Train preprocessing within scikit-learn pipelines, use continuous scores for ROC-AUC and fixed default labels for other metrics, and preserve all available repeat examinations while clustering uncertainty by patient. Report actual confusion counts, feature importance and model limitations. See [methodology](09_methodology.md).

## Ethics and expected contribution

Use pseudonymized data for educational research. Exclude demographic identifiers from predictors and avoid row-level data redistribution. The model predicts dataset labels relative to one center and device. Diagnostic features used during label review introduce potential incorporation. Clinical screening, early-stage detection, calibration and generalization require separate validation. The simulated review led to an explicit repeat-record audit, a shared-reference limitation and patient-cluster uncertainty.

## References

See [evidence matrix](evidence_matrix.csv) and [verified references](references.bib).
