"""Model reliance measured on the held-out partition."""
import pandas as pd
from sklearn.inspection import permutation_importance

def explain(models, test, settings):
    features = settings["features"]
    rows = []
    for name, model in models.items():
        result = permutation_importance(
            model, test[features], test["label"], scoring="roc_auc",
            n_repeats=settings["permutation_repeats"], random_state=settings["seed"],
        )
        for feature, mean, std in zip(features, result.importances_mean, result.importances_std):
            rows.append((name, feature, "permutation_auc_drop", mean, std))
    logistic = models["Logistic Regression"].named_steps["classifier"]
    rows.extend(
        ("Logistic Regression", feature, "standardized_coefficient", value, None)
        for feature, value in zip(features, logistic.coef_[0])
    )
    return pd.DataFrame(rows, columns=["model", "feature", "method", "value", "permutation_sd"])

def logistic_contributions(model, sample):
    standardized = model[:-1].transform(sample)[0]
    classifier = model.named_steps["classifier"]
    return pd.Series(standardized * classifier.coef_[0], index=sample.columns), classifier.intercept_[0]
