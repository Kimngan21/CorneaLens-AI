# Questions and operational definitions

1. How do three fixed conventional classifiers discriminate adjudicated keratoconus from clinically normal examinations on the same patient-disjoint CornOrb v3 test partition?
2. Which recorded morphological variables show the largest marginal effect on model discrimination when permuted, and what are the direction and magnitude of standardized logistic coefficients?

The independent experimental factor is algorithm family. Predictors are the six prespecified morphological features. The target is the adjudicated exam label with 1 for keratoconus. Dependent outcomes are held-out ROC-AUC, balanced accuracy, accuracy, precision, sensitivity, specificity, F1, confusion counts and permutation AUC drop. Controls include dataset version, publisher partition, feature list, training-only preprocessing and the default classifier rules. Classifier ranks are empirical. No algorithm was prespecified to win. Association with these labels and nonzero reliance are nondirectional hypotheses, summarized descriptively without significance claims or a model-selection decision based on the test set.

ROC-AUC uses continuous scores and average credit for ties. Threshold metrics use the built-in decision rule. Patient-cluster intervals reflect uncertainty conditional on the fitted models and this test cohort. RQ3 on a reduced subset is deferred. Main validity threats include cohort spectrum, shared diagnostic inputs, repeat examinations, data quality anomalies and single-device recruitment.
