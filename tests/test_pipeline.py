"""Synthetic fixtures test software behavior only."""
import json

import joblib
import numpy as np
import pandas as pd
import pytest
from streamlit.testing.v1 import AppTest

from src.data_loader import ROOT, config, load_dataset, validate
from src.evaluate import bootstrap_intervals, continuous_scores, metrics
from src.explainability import logistic_contributions
from src.preprocessing import partition
from src.train import train_models

FEATURES = config()["features"]

@pytest.fixture
def frame():
    rng = np.random.default_rng(42)
    rows = []
    for person in range(12):
        for eye in ("OD", "OS"):
            test = person >= 8
            row = dict(patient_code=f"fixture-{person}", eye=eye, label=person % 2,
                       split_80_20="test" if test else "train",
                       fold=np.nan if test else person % 5 + 1)
            row.update(zip(FEATURES, rng.uniform(10, 20, len(FEATURES))))
            rows.append(row)
    return pd.DataFrame(rows)

@pytest.mark.parametrize(("column", "value", "message"), [
    ("label", 3, "binary"), ("patient_code", "", "Patient codes"),
    ("kmax_D", "invalid", "Unable to parse"), ("eye", "OU", "laterality"),
    ("kmax_D", -1, "Nonpositive"), ("pachy_central", np.inf, "Infinite"),
])
def test_invalid_fields(frame, column, value, message):
    frame[column] = frame[column].astype(object)
    frame.loc[0, column] = value
    with pytest.raises(ValueError, match=message):
        validate(frame, FEATURES)

def test_missing_columns_and_measurements(frame):
    with pytest.raises(ValueError, match="Missing columns"):
        validate(frame.drop(columns="kmax_D"), FEATURES)
    frame.loc[0, "kmax_D"] = np.nan
    assert validate(frame, FEATURES)["kmax_D"].isna().sum() == 1

def test_duplicates_and_repeated_exams(frame):
    with pytest.raises(ValueError, match="Exact duplicate"):
        validate(pd.concat([frame, frame.iloc[[0]]]), FEATURES)
    extra = frame.iloc[[0]].copy()
    extra["kmax_D"] += 1
    assert len(validate(pd.concat([frame, extra]), FEATURES)) == len(frame) + 1
    extra["label"] = 1
    with pytest.raises(ValueError, match="Conflicting"):
        validate(pd.concat([frame, extra]), FEATURES)

def test_partitions_and_feature_allowlist(frame):
    with pytest.raises(ValueError, match="allowlist"):
        validate(frame, FEATURES + ["label"])
    training, testing = partition(frame, FEATURES)
    assert set(training.patient_code).isdisjoint(testing.patient_code)
    frame.loc[16, "patient_code"] = frame.loc[0, "patient_code"]
    with pytest.raises(ValueError, match="Patient overlap"):
        partition(frame, FEATURES)
    frame.loc[16, "patient_code"] = "fixture-8"
    frame.loc[0, "fold"] = 2
    with pytest.raises(ValueError, match="development folds"):
        partition(frame, FEATURES)

def test_training_scores_explanations_and_serialization(frame, tmp_path):
    frame.loc[0, "kmax_D"] = np.nan
    frame.loc[frame.split_80_20.eq("test"), "kmax_D"] = 9999
    training, testing = partition(validate(frame, FEATURES), FEATURES)
    models = train_models(training, config())
    model_file = tmp_path / "test.joblib"
    joblib.dump(models, model_file)
    restored = joblib.load(model_file)
    assert len(restored) == 3
    for name, model in models.items():
        assert list(model.feature_names_in_) == FEATURES
        np.testing.assert_allclose(model.named_steps["imputer"].statistics_, training[FEATURES].median())
        scores, _ = continuous_scores(model, testing[FEATURES])
        predicted = model.predict(testing[FEATURES])
        assert scores.shape == predicted.shape == testing.label.shape
        np.testing.assert_array_equal(predicted, restored[name].predict(testing[FEATURES]))
    logistic = models["Logistic Regression"]
    sample = testing[FEATURES].iloc[[0]]
    values, intercept = logistic_contributions(logistic, sample)
    assert values.sum() + intercept == pytest.approx(logistic.decision_function(sample)[0])

def test_metrics_and_bootstrap():
    actual, predicted, scores = [0, 0, 1, 1], [0, 1, 0, 1], [.1, .7, .6, .8]
    evaluated = metrics(actual, predicted, scores)
    assert evaluated["confusion_matrix"] == [[1, 1], [1, 1]]
    assert evaluated["sensitivity"] == evaluated["specificity"] == .5
    assert evaluated["roc_auc"] == .75
    assert all(0 <= value <= 1 for key, value in evaluated.items() if key != "confusion_matrix")
    report = bootstrap_intervals(actual, predicted, scores, ["a", "b", "a", "b"], 20, 42)
    assert report["valid_replicates"] == 20

def test_cornorb_loading_and_results(tmp_path):
    path = tmp_path / "wrong.csv"
    path.write_text("invalid")
    settings = config()
    with pytest.raises(ValueError, match="checksum mismatch"):
        load_dataset(path, settings)
    path = ROOT / settings["data_path"]
    if not path.is_file():
        pytest.skip("CornOrb CSV has not been downloaded")
    data = load_dataset(path, settings)
    train, test = partition(data, FEATURES)
    assert (len(train), len(test)) == (1163, 291)
    prediction_file = ROOT / "results/predictions.csv"
    if not prediction_file.is_file():
        pytest.skip("Experiment outputs have not been generated")
    predictions = pd.read_csv(prediction_file)
    reported = json.loads((ROOT / "results/metrics.json").read_text())
    for name, rows in predictions.groupby("model"):
        assert rows.source_row.tolist() == test.index.tolist()
        assert rows.actual.tolist() == test.label.tolist()
        calculated = metrics(rows.actual, rows.predicted, rows.score)
        assert calculated["confusion_matrix"] == reported["models"][name]["confusion_matrix"]
        assert calculated["roc_auc"] == pytest.approx(reported["models"][name]["roc_auc"])

@pytest.mark.parametrize("page", ["Research overview", "Dataset explorer", "Model comparison", "Prediction demo"])
def test_dashboard_pages(page):
    app = AppTest.from_file(str(ROOT / "app.py"), default_timeout=20).run()
    app.sidebar.radio[0].set_value(page).run()
    assert not app.exception
    assert app.header
    if page == "Prediction demo" and (ROOT / "results/metrics.json").is_file():
        assert len(app.selectbox) == 2
        app.selectbox[0].set_value("Random Forest").run()
        assert not app.exception and len(app.metric) == 3
