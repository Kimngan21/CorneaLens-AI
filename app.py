"""CorneaLens AI research dashboard. Run with streamlit run app.py."""
import json

import joblib
import pandas as pd
import streamlit as st

from src.data_loader import ROOT, config, load_dataset
from src.explainability import logistic_contributions

RESULTS = ROOT / "results"
FIGURES = RESULTS / "figures"
LABELS = {0: "Normal", 1: "Keratoconus"}

@st.cache_data
def read_csv(path, modified_at):
    return pd.read_csv(path)

@st.cache_data
def read_data(path, modified_at):
    return load_dataset(path, config())

@st.cache_resource
def read_models(path, modified_at):
    return joblib.load(path)

def read_saved_csv(name):
    path = RESULTS / name
    return read_csv(path, path.stat().st_mtime_ns)

def figure(name, caption):
    path = FIGURES / name
    if path.is_file():
        st.image(str(path), caption=caption)

def overview(report):
    st.header("Research overview")
    st.markdown(
        "Keratoconus is a corneal ectasia associated with thinning and irregular steepening. "
        "This project compares three tabular classifiers against adjudicated binary labels "
        "from Orbscan 3 examinations in the CornOrb cohort."
    )
    st.markdown(
        "1. How do Logistic Regression, Support Vector Machine, and Random Forest compare "
        "on the same patient-disjoint test records?\n"
        "2. Which recorded measurements do the classifiers rely on within this experiment?"
    )
    if report:
        a, b, c = st.columns(3)
        a.metric("Exam records", report["dataset"]["records"])
        b.metric("Patients", report["dataset"]["patients"])
        c.metric("Test patients", report["test"]["patients"])
    st.markdown(
        "Median imputation and scaling, where applicable, were fitted on training data. "
        "Test predictions were scored per examination. Repeat records and fellow eyes were grouped "
        "by patient for partitioning and uncertainty estimates."
    )
    st.info(
        "The cohort excludes diagnostically uncertain and subclinical cases. "
        "Morphology measurements and the adjudicated label draw on the same examinations. "
        "External validation and calibration would require separate studies."
    )
    st.markdown("[CornOrb v3](https://doi.org/10.5281/zenodo.20542091) · "
                "[Data descriptor](https://doi.org/10.3390/data11090227)")

def explorer(report):
    st.header("Dataset explorer")
    if not report:
        st.info("Run the experiment to generate the dataset summaries.")
        return
    labels = report["dataset"]["by_label"]
    st.bar_chart(pd.Series({LABELS[int(key)]: count for key, count in labels.items()},
                           name="Exam records"))
    st.subheader("Measurements and missing values")
    dictionary = pd.read_csv(ROOT / "data/data_dictionary.csv")
    selected = dictionary.loc[dictionary["field"].isin(report["configuration"]["features"])]
    st.dataframe(selected.assign(
        missing_measurements=selected["field"].map(report["dataset"]["missing_measurements"])
    )[["field", "unit", "description", "missing_measurements"]], hide_index=True)
    st.caption("Distributions and correlations use only the development partition.")
    figure("distributions.png", "Training distributions by adjudicated label")
    figure("boxplots.png", "Training box plots by adjudicated label")
    figure("correlation.png", "Training Spearman correlations")

def comparison(report):
    st.header("Model comparison")
    if not report:
        st.info("Run the experiment to generate performance estimates.")
        return
    results = pd.DataFrame(report["models"]).T.drop(columns=["bootstrap", "confusion_matrix"])
    st.dataframe(results.astype(float).style.format("{:.3f}"))
    intervals = [
        {"Model": name, "ROC-AUC 95% interval": "–".join(f"{x:.3f}" for x in row["bootstrap"]["roc_auc_95"]),
         "Balanced accuracy 95% interval": "–".join(f"{x:.3f}" for x in row["bootstrap"]["balanced_accuracy_95"])}
        for name, row in report["models"].items()
    ]
    st.dataframe(pd.DataFrame(intervals), hide_index=True)
    st.caption("Intervals use patient-cluster bootstrap resampling of the held-out partition.")
    figure("confusion_matrices.png", "Rows are adjudicated labels and columns are predicted labels.")
    figure("roc_curves.png", "ROC curves on the shared 291 examination records.")
    figure("feature_importance.png", "Global model reliance estimated by held-out permutation.")

def prediction(report):
    st.header("Explainable prediction demo")
    st.caption("Inspect existing de-identified test records. Scores are model outputs without clinical calibration.")
    if not report:
        st.info("Run the experiment to create sample predictions.")
        return
    scores = read_saved_csv("predictions.csv")
    name = st.selectbox("Model", report["models"])
    subset = scores.loc[scores["model"].eq(name)].set_index("source_row")
    row_id = st.selectbox("Held-out examination", subset.index.tolist(),
                          format_func=lambda value: f"CSV record {value + 1}")
    row = subset.loc[row_id]
    a, b, c = st.columns(3)
    a.metric("Adjudicated label", LABELS[int(row["actual"])])
    b.metric("Model class", LABELS[int(row["predicted"])])
    c.metric("Uncalibrated score", f"{row['score']:.3f}")
    st.caption(str(row["score_type"]).replace("_", " "))
    features = report["configuration"]["features"]
    path = ROOT / config()["data_path"]
    if path.is_file():
        try:
            sample = read_data(path, path.stat().st_mtime_ns).loc[[row_id], features]
        except (OSError, ValueError) as error:
            st.error(f"Sample measurements are unavailable: {error}")
        else:
            st.dataframe(sample.T.rename(columns={row_id: "Measurement"}))
            model_path = ROOT / "models/pipelines.joblib"
            if name == "Logistic Regression" and model_path.is_file():
                fitted = read_models(model_path, model_path.stat().st_mtime_ns)[name]
                values, intercept = logistic_contributions(fitted, sample)
                st.bar_chart(values.rename("Contribution to decision score"), horizontal=True)
                st.caption(f"Signed local contributions plus intercept ({intercept:.3f}) equal the decision score.")
    else:
        st.info("Download the verified CornOrb CSV to display individual measurements.")
    importance = read_saved_csv("feature_importance.csv")
    global_values = importance.loc[
        importance["model"].eq(name) & importance["method"].eq("permutation_auc_drop")
    ].set_index("feature")["value"]
    st.subheader("Global permutation importance")
    st.bar_chart(global_values.rename("Mean ROC-AUC drop"), horizontal=True)
    st.caption("These values summarize the held-out set. Correlated measurements can share model reliance.")

def main():
    st.set_page_config(page_title="CorneaLens AI", layout="wide")
    st.title("CorneaLens AI")
    st.warning("Educational research prototype. For dataset exploration only. No personal diagnosis.")
    report_path = RESULTS / "metrics.json"
    report = json.loads(report_path.read_text()) if report_path.is_file() else None
    pages = {
        "Research overview": overview,
        "Dataset explorer": explorer,
        "Model comparison": comparison,
        "Prediction demo": prediction,
    }
    page = st.sidebar.radio("Research dashboard", pages)
    pages[page](report)

if __name__ == "__main__":
    main()
