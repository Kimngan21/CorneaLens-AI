# CornOrb v3 dataset card

**Source**. Mohammed El Amine Lazouni and Mostafa El Habib Daho, Zenodo version 3, 2026-06-04. Repository: [DOI 10.5281/zenodo.20542091](https://doi.org/10.5281/zenodo.20542091). Associated peer-reviewed [CornOrb data descriptor](https://doi.org/10.3390/data11090227). This analysis uses only the released clinical-annotation CSV, without maps. The downloaded bytes matched the repository MD5 of 983fda79c62fbe54d7fa9e83f440cfee.

**Access and scope**. Zenodo lists v3 as open and CC BY 4.0. The article describes intended non-commercial research and educational use. This study uses it for research and education and directs readers to the original source for the CSV. The earlier v1.1 files are restricted and were excluded. The release contains pseudonymized patient codes, age, sex and laterality. No direct identifiers are collected by this project.

**Population and reference standard**. The descriptor documents a retrospective single ophthalmology center in Algeria using Orbscan 3. It retained interpretable reports with a confident normal or keratoconus label and consistent file linkage. It excluded borderline, suspected, forme-fruste, subclinical and otherwise uncertain examinations. Two junior ophthalmologists independently reviewed examinations, with senior adjudication of disagreements. No single numeric rule determined labels, and reviewers used Orbscan findings alongside clinical information. Original reviewer ratings, external reference labels and severity grades are unavailable.

| Population unit | Total | Training | Test |
| --- | ---: | ---: | ---: |
| Examination records | 1454 | 1163 | 291 |
| Unique patient-eye pairs in CSV | 1407 | 1128 | 279 |
| Distinct patient codes | 744 | 595 | 149 |
| Normal examinations | 889 | 711 | 178 |
| Keratoconus examinations | 565 | 452 | 113 |

The record description calls the 1454 rows eyes. The pinned CSV has 46 patient-eye pairs with multiple rows (93 rows at those pairs) and no exact row duplicates or conflicting labels within a pair. The records contain no visit timestamp to order repeated rows. The code keeps those rows and reports examination-level outcomes. All repeated rows stay within a patient partition. No eligible morphology values are missing. The 291 empty fold values belong to the test partition and are intentional. Seven records report thinnest thickness above central thickness and three Kmax values below 10 D are quality flags. Their original values were retained because the source reports and correction rules are unavailable.

**Other candidates screened**

- [CornOrb v1.1](https://doi.org/10.5281/zenodo.17127265), same source authors, public metadata with restricted files and superseded by v3.
- [Tan, Mendeley Data](https://doi.org/10.17632/yr8hbwmsvy.1), tabular corneal refraction in participants without corneal diseases. Excluded because it lacks a keratoconus class.
- [Keratoconus Detection Corneal Maps catalog entry](https://khosravipooya.com/EyeDataHub/datasets/corneal_topography-index/), Kaggle image collection. Excluded because the required structured measurements, licensing and patient grouping were not verified.
- [NLM Dataset Catalog](https://datasetcatalog.nlm.nih.gov/searchResults?filters=&page=1&query=Keratoconus&size=10&sort=rel) listed Figshare omics data, outside the morphology scope. PhysioNet and other supplementary-material searches yielded no qualifying replacement in the reviewed results.

File headers and units are documented in the [data dictionary](data_dictionary.csv). Internal descriptive aliases map four published CSV headers without transforming values.
