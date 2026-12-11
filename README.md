# CorneaLens AI

A CPU-only research prototype comparing interpretable and conventional classifiers for adjudicated keratoconus versus normal corneas using six Orbscan 3 measurements. The Streamlit dashboard covers the study design, data and performance summaries, and existing held-out sample predictions.

**Research use only.** The dataset consists of clinically definite cases and controls. Personal diagnosis, early-stage detection, grading and progression prediction are outside the scope.

## Research questions

1. How do Logistic Regression, RBF SVM and Random Forest compare on a shared patient-disjoint holdout?
2. Which recorded morphology features drive the model scores under permutation and logistic coefficient analysis?

## Reproduce

Use Python 3.12. From the unpacked project root:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

curl -fL 'https://zenodo.org/records/20542091/files/clinical_data_and_labels.csv?download=1' \
  -o data/clinical_data_and_labels.csv

python scripts/run_experiments.py
pytest -q
streamlit run app.py
```

On Windows PowerShell activate with `.venv\Scripts\Activate.ps1`. Instead of curl, download the specific CSV from the [v3 record](https://zenodo.org/records/20542091) and place it under `data/`. The runner enforces the release checksum before fitting. The raw CSV and fitted binary are acquired or generated locally. Saved aggregate results and predictions let the dashboard display the model comparison without retraining. Sample measurements need the CSV, and additive logistic contributions require the generated model. Leave Streamlit bound to local access when exploring data.

## Design and dataset

CornOrb v3 is an open Zenodo release by Mohammed El Amine Lazouni and Mostafa El Habib Daho (DOI 10.5281/zenodo.20542091). The authors describe a retrospective single-center Algerian cohort and two-reviewer binary adjudication using clinical and Orbscan 3 findings. The CSV audit resolved 1,454 records into 1,407 patient-eye pairs across 744 patients. The official holdout comprises 291 records from 149 patient codes, with zero training/test overlap. The research protocol uses fixed model settings, training-only imputation/scaling and patient-cluster bootstrap intervals for two performance summaries.

Architecture: see [Mermaid diagram](docs/architecture.mmd). Provenance, repeat records, licensing statements, units and candidates are covered in the [dataset card](data/dataset_card.md). The source file is read only for experiment reproduction and local sample exploration.

## Test-partition results

| Classifier | ROC-AUC | Sensitivity | Specificity | False negatives |
| --- | ---: | ---: | ---: | ---: |
| Logistic Regression | 0.9862 | 83.19% | 100% | 19 |
| RBF SVM | 0.9928 | 87.61% | 100% | 14 |
| Random Forest | 0.9991 | 92.04% | 100% | 9 |

Specificity is observed on 178 normal records. The highest mean permutation AUC drop came from thinnest pachymetry for each model. Shared measurement inputs to the reference diagnosis, a clear-cut disease spectrum, repeated records and the single-device cohort limit interpretation. See [experimental results](results/evaluation_report.md), [final research report](research/final_research_report.md), [methodology](research/09_methodology.md), and [bibliography](research/references.bib).
