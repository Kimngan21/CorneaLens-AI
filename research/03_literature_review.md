# Literature review

Ten verified records were mapped by evidence type and applicability. This evidence map is narrower than a systematic review. The [evidence matrix](evidence_matrix.csv) records labels, sample units, metrics and access.

## Findings

- **Clinical spectrum.** The 2026 global consensus updates disease definitions and staging. The CornOrb descriptor explicitly excludes borderline and subclinical cases. Ruiz Hidalgo et al. (2016) reported different SVM classification results for definite KC and forme fruste KC. Guo et al. also observed that index discrimination depended on the target group. Differences in reference standards and cohorts prevent direct numerical ranking across papers.
- **Tabular methods.** Smadja et al. used an interpretable decision tree with dual Scheimpflug features. Ruiz Hidalgo et al. used Pentacam data with SVM. Cao et al. compared eight conventional algorithms and later evaluated PCA. Hence comparison and feature reduction have substantive prior art.
- **Validation and explainability.** Ruiz Hidalgo et al. (2017) reported varying agreement against two specialist reference assessments. Some other accessible abstracts did not specify patient grouping. The review by Cao et al. (2022) found incomplete methodological reporting. Wang and Qin's prospective pilot used a different architecture for explainable topography. The current project uses classical ML on the publisher-provided patient split and describes conditional model reliance.
- **Transportability.** Published approaches vary between Orbscan, dual Scheimpflug and Pentacam, with some adding Corvis biomechanics. A shared feature name does not imply device equivalence. CornOrb can evaluate within-cohort discrimination. Its single-center sample, excluded disease spectrum and integrated label process limit applicability.

## Candidate feature definitions

| Feature | Definition and typical unit | CornOrb CSV |
| --- | --- | --- |
| K1 and K2 | Keratometric power along flat and steep principal meridians, respectively (D) | Absent |
| Kmax | Reported maximum keratometric power (D), implementation depends on device | Present |
| Central and thinnest pachymetry | Thickness at the designated central location and the measured minimum, respectively (µm) | Present |
| Corneal astigmatism | Cylinder power (D). Axis is a separate angular field (degrees). | Power used as released |
| Anterior and posterior elevation | Surface height relative to a defined reference surface and analysis zone (µm) | Maps are available separately |
| ISV | Pentacam surface-variance index based on variation in sagittal radii. Reported as a vendor index. | Absent |
| IVA | Pentacam vertical-asymmetry index derived from superior/inferior curvature asymmetry (mm in device literature). | Absent |
| KI | Pentacam inferior/superior mean-radius ratio (dimensionless). | Absent |
| BAD-D | Composite Belin–Ambrósio deviation score relative to a reference population (standardized, dimensionless). | Absent |
| Anterior and posterior asphericity | Orbscan descriptors of anterior/posterior shape departure from a sphere (dimensionless). | Present |

Sources for terms and units: [CornOrb Table 2](https://www.mdpi.com/2306-5729/11/9/227), [Pentacam device interpretation guide](https://www.pentacam.com/fileadmin/user_upload/pentacam.de/downloads/interpretations-leitfaden/Pentacam_Interpretation_Guide_Ophth_EN_0624.pdf), [Pentacam indices](https://pmc.ncbi.nlm.nih.gov/articles/PMC4881219/), [three-device comparison](https://pmc.ncbi.nlm.nih.gov/articles/PMC7840368/), [reported IVA units](https://www.mdpi.com/2075-4418/16/21/3506).
