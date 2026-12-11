"""Reproduce the prespecified CornOrb experiment and export its evidence."""
import json
import logging
import sys
import tempfile
from importlib.metadata import version
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import joblib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from sklearn.metrics import ConfusionMatrixDisplay, roc_curve

from src.data_loader import ROOT, config, load_dataset, quality_summary
from src.evaluate import bootstrap_intervals, continuous_scores, metrics
from src.explainability import explain
from src.preprocessing import partition
from src.train import train_models

def save_figure(fig, location):
    fig.savefig(location, dpi=150, bbox_inches="tight")
    plt.close(fig)

def eda(data, features, location):
    fig, axes = plt.subplots(2, 3, figsize=(13, 7), layout="constrained")
    for feature, ax in zip(features, axes.flat):
        sns.histplot(data, x=feature, hue="label", element="step", ax=ax)
    save_figure(fig, location / "distributions.png")
    fig, axes = plt.subplots(2, 3, figsize=(13, 7), layout="constrained")
    for feature, ax in zip(features, axes.flat):
        sns.boxplot(data, x="label", y=feature, ax=ax)
    save_figure(fig, location / "boxplots.png")
    fig, ax = plt.subplots(figsize=(8, 6))
    sns.heatmap(data[features].corr(method="spearman"), vmin=-1, vmax=1,
                cmap="vlag", annot=True, ax=ax)
    save_figure(fig, location / "correlation.png")
    fig, ax = plt.subplots(figsize=(5, 3))
    sns.countplot(data, x="label", ax=ax)
    ax.set(xlabel="Adjudicated label (0 normal, 1 keratoconus)", ylabel="Exam records")
    save_figure(fig, location / "class_distribution.png")

def run(settings, data, output, model_path):
    features = settings["features"]
    train, test = partition(data, features)
    figures = output / "figures"
    figures.mkdir(parents=True)
    model_path.mkdir()
    logging.info("Verified %s | train=%s | test=%s", settings["dataset_version"], len(train), len(test))
    models = train_models(train, settings)
    joblib.dump(models, model_path / "pipelines.joblib")
    report = {
        "status": "completed",
        "configuration": settings,
        "environment": {name: version(name) for name in ("numpy", "pandas", "scikit-learn", "joblib")},
        "dataset": quality_summary(data, features),
        "train": quality_summary(train, features),
        "test": quality_summary(test, features),
        "patient_overlap": 0,
        "models": {},
    }
    assignments = data[["split_80_20", "fold"]].copy()
    assignments.index.name = "source_row"
    assignments.to_csv(output / "split_assignments.csv")
    records = []
    fig, confusion_axes = plt.subplots(1, len(models), figsize=(12, 4), layout="constrained")
    roc_fig, roc_ax = plt.subplots(figsize=(6, 5))
    actual = test["label"]
    for (name, model), ax in zip(models.items(), confusion_axes):
        inputs = test[features]
        predicted = model.predict(inputs)
        scores, score_type = continuous_scores(model, inputs)
        if predicted.shape != actual.shape or scores.shape != actual.shape:
            raise RuntimeError("Inconsistent prediction dimensions.")
        values = metrics(actual, predicted, scores)
        if not all(0 <= value <= 1 for key, value in values.items() if key != "confusion_matrix"):
            raise RuntimeError("A metric is outside its valid range.")
        values["bootstrap"] = bootstrap_intervals(
            actual, predicted, scores, test["patient_code"],
            settings["bootstrap_repeats"], settings["seed"],
        )
        report["models"][name] = values
        logging.info("%s | AUC %.6f | confusion %s", name, values["roc_auc"], values["confusion_matrix"])
        records.append(pd.DataFrame({
            "source_row": test.index, "model": name, "actual": actual.to_numpy(),
            "predicted": predicted, "score": scores, "score_type": score_type,
        }))
        ConfusionMatrixDisplay(np.asarray(values["confusion_matrix"])).plot(ax=ax, colorbar=False, cmap="Blues")
        ax.set_title(name)
        false_positive_rate, true_positive_rate, _ = roc_curve(actual, scores)
        roc_ax.step(false_positive_rate, true_positive_rate, where="post",
                    label=f"{name} (AUC {values['roc_auc']:.4f})")
    roc_ax.plot([0, 1], [0, 1], linestyle=":", color="gray")
    roc_ax.set(xlabel="False positive rate", ylabel="True positive rate")
    roc_ax.legend(loc="lower right")
    save_figure(fig, figures / "confusion_matrices.png")
    save_figure(roc_fig, figures / "roc_curves.png")
    predictions = pd.concat(records, ignore_index=True)
    predictions.to_csv(output / "predictions.csv", index=False)
    errors = predictions.loc[predictions["actual"] != predictions["predicted"]].copy()
    errors["error"] = errors["actual"].map({0: "false_positive", 1: "false_negative"})
    errors.to_csv(output / "error_analysis.csv", index=False)
    importance = explain(models, test, settings)
    importance.to_csv(output / "feature_importance.csv", index=False)
    fig, ax = plt.subplots(figsize=(9, 6), layout="constrained")
    sns.barplot(importance.query("method == 'permutation_auc_drop'"),
                y="feature", x="value", hue="model", ax=ax)
    ax.axvline(0, color="gray", linewidth=1)
    ax.set_xlabel("Mean held-out ROC-AUC drop after shuffling one feature")
    save_figure(fig, figures / "feature_importance.png")
    for name, subset in [("train", train), ("test", test)]:
        subset.groupby("label")[features].describe().to_csv(output / f"{name}_descriptives.csv")
    eda(train, features, figures)
    (output / "metrics.json").write_text(json.dumps(report, indent=2) + "\n")
    return report

def main():
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")
    logging.getLogger("matplotlib").setLevel(logging.WARNING)
    settings = config()
    try:
        data = load_dataset(ROOT / settings["data_path"], settings)
    except (OSError, ValueError) as error:
        raise SystemExit(f"Clinical evaluation blocked: {error}") from error
    with tempfile.TemporaryDirectory(dir=ROOT) as directory:
        stage = Path(directory)
        report = run(settings, data, stage / "results", stage / "models")
        # Publish the metrics last so the dashboard sees the run marker after its dependencies.
        for file in sorted(stage.glob("*/*"), key=lambda path: path.name == "metrics.json"):
            if file.is_dir():
                for figure in file.iterdir():
                    figure.replace(ROOT / "results/figures" / figure.name)
            else:
                file.replace(ROOT / file.parent.name / file.name)
    print(json.dumps(report["models"], indent=2))

if __name__ == "__main__":
    main()
