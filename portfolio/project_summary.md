# Portfolio summary

**GitHub description**  
Reproducible comparison of three conventional keratoconus classifiers using CornOrb v3, patient-disjoint evaluation, and a Streamlit research dashboard.

## Research abstract

CorneaLens AI evaluates Logistic Regression, RBF SVM and Random Forest for classifying adjudicated keratoconus versus normal Orbscan 3 examinations. On 291 held-out examination records from 149 patients, Random Forest had observed ROC-AUC 0.9991 and missed 9 of 113 positive records. The largest held-out permutation AUC drop for every model was associated with shuffling thinnest pachymetry. Results are specific to the study cohort and reference standard. The project is an unpublished educational benchmark.

## Demonstration script

1. Open Research overview and show why the split unit is the patient while the evaluation unit is the examination.
2. Open Dataset explorer and discuss the correlation between central and thinnest pachymetry.
3. Open Model comparison and compare the 19, 14 and 9 false negatives under default decisions. Explain why zero false positives in this cohort does not establish perfect specificity.
4. Open Prediction demo and select an existing held-out row. Describe the logistic score as the intercept plus signed standardized feature contributions. Switch to SVM to demonstrate its signed decision score.
5. End with the source cohort exclusions, shared reference examination and scope of the reported results. State your confirmed contribution and the extent of AI assistance.
