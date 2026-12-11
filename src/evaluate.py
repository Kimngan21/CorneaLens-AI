"""Eye-level point estimates with patient-cluster bootstrap intervals."""
import numpy as np
from sklearn.metrics import confusion_matrix, roc_auc_score

def continuous_scores(model, inputs):
    if hasattr(model, "decision_function"):
        return model.decision_function(inputs), "decision_function"
    positive = list(model.classes_).index(1)
    return model.predict_proba(inputs)[:, positive], "positive_class_leaf_fraction_score"

def metrics(actual, predicted, scores):
    tn, fp, fn, tp = map(int, confusion_matrix(actual, predicted, labels=[0, 1]).ravel())
    sensitivity = tp / (tp + fn)
    specificity = tn / (tn + fp)
    return {
        "accuracy": (tp + tn) / (tp + tn + fn + fp),
        "balanced_accuracy": (sensitivity + specificity) / 2,
        "precision": tp / (tp + fp) if tp + fp else 0.0,
        "sensitivity": sensitivity,
        "specificity": specificity,
        "f1": 2 * tp / (2 * tp + fp + fn),
        "roc_auc": float(roc_auc_score(actual, scores)),
        "confusion_matrix": [[tn, fp], [fn, tp]],
    }

def bootstrap_intervals(actual, predicted, scores, groups, repeats, seed):
    actual, predicted, scores, groups = map(np.asarray, (actual, predicted, scores, groups))
    clusters = [np.flatnonzero(groups == group) for group in np.unique(groups)]
    rng = np.random.default_rng(seed)
    aucs, balanced = [], []
    for draw in rng.integers(len(clusters), size=(repeats, len(clusters))):
        rows = np.concatenate([clusters[i] for i in draw])
        if np.unique(actual[rows]).size != 2:
            continue
        values = metrics(actual[rows], predicted[rows], scores[rows])
        aucs.append(values["roc_auc"])
        balanced.append(values["balanced_accuracy"])
    return {
        "valid_replicates": len(aucs),
        "roc_auc_95": np.quantile(aucs, [.025, .975]).tolist() if aucs else None,
        "balanced_accuracy_95": np.quantile(balanced, [.025, .975]).tolist() if balanced else None,
    }
