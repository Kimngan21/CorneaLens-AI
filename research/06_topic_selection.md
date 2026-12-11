# Topic selection

| Direction | Clinical relevance | Dataset and validation | Effort and decision |
| --- | --- | --- | --- |
| A. Normal versus keratoconus | Relevant for understanding morphology of clear cases | Verified adjudicated binary labels and patient-disjoint partition | Low CPU cost. Selected task. |
| B. Reduced feature subset | Relevant for understanding redundant morphology measures | Data supports a prespecified comparison. Literature already studies reduction. | Moderate additional effort with multiplicity and tuning risks. Deferred. |
| C. Compare and interpret conventional classifiers | Relevant to methodological reproducibility | Same held-out records for all three algorithms and a common reliance statistic | Low to moderate effort. Selected analytical design with A. |
| D. Subclinical or early-stage classification | Clinically important | Dataset excludes uncertain and subclinical cases and lacks stages | Infeasible and high risk of overclaiming. Out of scope. |

A and C support a reproducible educational demonstration. The dashboard uses external clinical labels solely as a retrospective research benchmark.
