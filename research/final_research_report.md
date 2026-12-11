# CorneaLens AI — Final research report

## Abstract

This study benchmarked Logistic Regression, RBF Support Vector Machine and Random Forest using six tabular corneal morphology measurements from CornOrb v3. The endpoint was adjudicated normal versus keratoconus at the examination level. The published test partition contained 291 records from 149 patients, with no patients in both training and test. ROC-AUC ranged from 0.9862 to 0.9991. Thinnest corneal thickness had the largest mean held-out permutation ROC-AUC drop in all three pipelines. The findings describe discrimination within this retrospective cohort.

## Background and purpose

Clinical assessment integrates corneal shape and thickness, with diagnostic uncertainty at the borderline of the disease spectrum. Published work already compares classical models and reduced feature sets. This project contributes an inspectable implementation, cohort audit, common experimental conditions and an interactive research dashboard. See the [literature review](03_literature_review.md).

## Design

We verified the versioned source and checksum, audited the predefined patient partition, and used identical predictors and test rows across algorithms. The cohort comprised 1,454 examinations, 1,407 unique patient-eye combinations and 744 patient codes. Six numerical features had no missing values. Clinical data quality flags and repeated examinations were retained as released. Imputers and scalers were fitted on development data. All configurations were fixed, no threshold tuning was performed and patient clustering was preserved when estimating uncertainty. See the [methodology](09_methodology.md) and [dataset card](../data/dataset_card.md).

## Results and discussion

**RQ1.** On the selected test partition Random Forest had the highest observed ROC-AUC (0.9991) and sensitivity (92.04%), followed by SVM (0.9928, 87.61%) and Logistic Regression (0.9862, 83.19%). These are conditional estimates, without a test of between-model differences. All algorithms had zero false positives across 178 normal records. Misses had less extreme median corneal morphologies than the entire positive group. Examination-level weighting gives repeated examinations more influence on the point estimates.

**RQ2.** Thinnest pachymetry was consistently first by the chosen feature-importance method. Central pachymetry was highly correlated with it. Predictor dependence and incorporation of device measurements into the labeling process matter more for clinical interpretation than a coefficient ranking. A third question on feature subsets was deferred. The [evaluation report](../results/evaluation_report.md) gives counts, intervals and error profiles.

## Limitations and future research

The source is a single retrospective Algerian cohort and acquisition platform. Definitive cases and clear controls reduce ambiguity relative to a real referral population. Clinical adjudication used Orbscan findings related to the predictors and lacks a fully independent quantitative reference. Three unusually low published Kmax values and seven measured thickness inconsistencies need source-level clarification. Repeat examinations have no available visit ordering. Participant grouping protects train/test separation, but it cannot remove differences in weighting, acquisition, or label spectrum. The test cohort's class balance may differ from clinical prevalence. Uncalibrated outputs cannot support an individual's disease probability. Before studying prospective clinical use, use independent centers, device-aware harmonization, adjudication independent of predictor construction where feasible, calibration, and a predeclared analysis of thresholds and rare error groups.

## Ethics and dissemination

The source dataset is pseudonymized. Analysis exports use CSV row positions rather than patient codes. The dashboard is a research-only demonstration for reviewed dataset samples. This project is AI-assisted, unpublished and has no external clinical validation. See the [research proposal](10_research_proposal.md), [review questions](expert_validation_questions.md), and [references](references.bib).
