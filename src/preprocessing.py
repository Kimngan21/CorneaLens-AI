"""Apply the publisher's patient partition and create train-only transformers."""
import pandas as pd
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

def partition(data, features):
    if set(data["split_80_20"]) != {"train", "test"}:
        raise ValueError("Expected the publisher's train and test partitions.")
    train = data.loc[data["split_80_20"].eq("train")].copy()
    test = data.loc[data["split_80_20"].eq("test")].copy()
    if set(train["patient_code"]) & set(test["patient_code"]):
        raise ValueError("Patient overlap across the train/test partition.")
    if set(train["label"]) != {0, 1} or set(test["label"]) != {0, 1}:
        raise ValueError("Both classes are required in each partition.")
    fold = pd.to_numeric(train["fold"], errors="coerce")
    if not fold.isin([1, 2, 3, 4, 5]).all() or test["fold"].notna().any():
        raise ValueError("Invalid publisher fold assignments.")
    if fold.groupby(train["patient_code"]).nunique().gt(1).any():
        raise ValueError("Patient overlap across development folds.")
    if train[features].isna().all().any():
        raise ValueError("A training feature has no observed measurements.")
    return train, test

def model_pipeline(estimator, scaled):
    steps = [("imputer", SimpleImputer(strategy="median"))]
    if scaled:
        steps.append(("scaler", StandardScaler()))
    return Pipeline(steps + [("classifier", estimator)])
