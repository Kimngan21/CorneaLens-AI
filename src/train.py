"""Prespecified, CPU-only classifiers trained on the same feature set."""
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.svm import SVC

from src.preprocessing import model_pipeline

def train_models(train, settings):
    seed = settings["seed"]
    estimators = {
        "Logistic Regression": (LogisticRegression(**settings["logistic"], random_state=seed), True),
        "Support Vector Machine": (SVC(**settings["svm"]), True),
        "Random Forest": (RandomForestClassifier(**settings["forest"], random_state=seed), False),
    }
    features = settings["features"]
    return {
        name: model_pipeline(estimator, scaled).fit(train[features], train["label"])
        for name, (estimator, scaled) in estimators.items()
    }
