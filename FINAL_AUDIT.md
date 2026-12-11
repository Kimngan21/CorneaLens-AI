# CorneaLens AI final audit

Audit by a separate technical method in the same work environment. No human expert, independent institution or clinical validation was involved.

| Deliverable | Status | Audit evidence |
| --- | --- | --- |
| `research/01_research_orientation.md` | Completed and verified | Consensus and dataset descriptor checked. Research-only use and class scope specified. |
| `research/02_search_strategy.md`, `search_log.csv`, `references.bib` | Completed and verified | Date, query text, sources and access recorded. Twelve distinct records screened for the documented set and ten included. Bounded retrieval. |
| `research/evidence_matrix.csv`, `03_literature_review.md` | Completed and verified | Included references identified by DOI or PMID. Counts distinguish eyes, examinations and patients. Unknown source facts labeled. |
| `research/04_candidate_research_gaps.md`, `05_gap_validation.md` | Completed and verified | Counterexamples disprove broad novelty claims for model comparison, interpretability, dimension reduction and grouped validation. |
| `research/06_topic_selection.md`, `07_research_questions.md` | Completed and verified | Two questions match the verified binary data. Optional feature subset deferred. |
| `research/08_conceptual_framework.md`, `docs/architecture.mmd` | Completed and verified | Diagram corresponds to implemented data flow and preprocessing. |
| `research/09_methodology.md`, `data/dataset_card.md`, `data/data_dictionary.csv`, `configs/experiment.json` | Completed and verified | Zenodo v3 checksum matched. Registry lists CC BY 4.0. Descriptor's educational/non-commercial intent respected. Raw header names, measurements, label assignment and partition verified. |
| `research/10_research_proposal.md`, `critical_review.md`, `expert_validation_questions.md` | Completed but not independently verified | Simulated reviews recorded. Clinical questions remain for qualified experts. |
| `src/`, `scripts/run_experiments.py`, `models/` | Completed and verified | Three models trained on identical allowed inputs with train-only fit. Joblib roundtrip tested and weight artifact regenerated locally by the runner. |
| `app.py` | Completed and verified | Streamlit health check and automated interactions across all four dashboard sections with real outputs. |
| `tests/`, `qa/` | Completed and verified | Sixteen pytest cases passed. Captured a non-failing dependency deprecation warning. Execution and reproducibility logs preserved. |
| `results/predictions.csv`, `metrics.json`, `feature_importance.csv`, `error_analysis.csv`, `figures/`, `evaluation_report.md` | Completed and verified | 873 prediction rows across 291 shared records. Standard-library recomputation agreed with the saved confusion metrics and pairwise AUC. Independent output hash comparison after a repeated run matched the five tabular artifacts. |
| `research/final_research_report.md`, `README.md`, `requirements.txt`, `.gitignore` | Completed and verified | Area estimates, data caveats, provenance and commands reflect implemented workflow and actual execution. |
| `portfolio/project_summary.md`, `interview_questions.md`, `cv_evidence_matrix.csv` | Completed and verified | Verified project facts with explicit evidence and scope. |
| `portfolio/cv_bullets_draft.md` | Partially completed | Drafts checked for factual basis and length. Finalization requires confirmation of the researcher's actual role. |
| `FINAL_AUDIT.md`, `PROJECT_STATUS.md` | Completed and verified | Technical checks, deliverables and residual scope recorded. |

## Important limitations

- Zero patient overlap protects the data split. Predictor/reference overlap remains an incorporation bias risk.
- The registry's record count describes 1,454 as eyes, while the verified CSV yields 1,407 unique patient-eye pairs. The run retains 93 examination rows at 46 repeated pairs and groups resampling by patient. Three low Kmax and seven unexpected thickness comparisons were retained without speculative correction.
- The single-center Orbscan cohort, exclusion of uncertain presentations and finite sample are material. Clinical deployment, screening, staging, external transport and calibration remain unverified.
- Results use anonymized row positions. The delivery omits source records and saved estimator binaries. Installation and access to CornOrb remain necessary for complete reruns.
