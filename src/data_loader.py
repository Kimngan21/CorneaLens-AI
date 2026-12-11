"""Read and validate the versioned CornOrb annotation table."""
import hashlib
import json
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
METADATA = ["patient_code", "eye", "label", "split_80_20", "fold"]
SOURCE_COLUMNS = {
    "astig_value_D": "astigmatism_D", "kmax_value_D": "kmax_D",
    "pachy_central_um": "pachy_central", "pachy_thinnest_um": "pachy_thinnest",
}
ELIGIBLE = {
    "astigmatism_D", "kmax_D", "pachy_central", "pachy_thinnest",
    "asphericity_anterior", "asphericity_posterior",
}

def config():
    return json.loads((ROOT / "configs/experiment.json").read_text())

def validate(frame, features):
    if not features or len(set(features)) != len(features) or set(features) - ELIGIBLE:
        raise ValueError("Features must be unique members of the morphology allowlist.")
    missing = set(METADATA + features) - set(frame)
    if missing:
        raise ValueError(f"Missing columns: {sorted(missing)}")
    data = frame.copy()
    patients = data["patient_code"].astype("string").str.strip()
    if patients.isna().any() or patients.eq("").any():
        raise ValueError("Patient codes must be present.")
    data["patient_code"] = patients
    if not data["eye"].isin(["OD", "OS"]).all():
        raise ValueError("Invalid eye laterality.")
    if data.duplicated().any():
        raise ValueError("Exact duplicate CSV rows.")
    if data.groupby(["patient_code", "eye"])["label"].nunique().gt(1).any():
        raise ValueError("Conflicting diagnostic labels for a patient-eye pair.")
    if not data["label"].isin([0, 1]).all() or set(data["label"]) != {0, 1}:
        raise ValueError("Expected both binary labels 0 and 1.")
    for column in features:
        values = pd.to_numeric(data[column], errors="raise").astype(float)
        if np.isinf(values).any():
            raise ValueError(f"Infinite value in {column}.")
        if column in {"kmax_D", "pachy_central", "pachy_thinnest"} and values.le(0).any():
            raise ValueError(f"Nonpositive value in {column}.")
        data[column] = values
    return data

def load_dataset(path, settings):
    payload = Path(path).read_bytes()
    digest = hashlib.md5(payload, usedforsecurity=False).hexdigest()
    if digest != settings["dataset_md5"]:
        raise ValueError(f"CSV checksum mismatch for {settings['dataset_version']}: {digest}")
    frame = pd.read_csv(path, dtype={"patient_code": "string"}).rename(columns=SOURCE_COLUMNS)
    return validate(frame, settings["features"])

def quality_summary(data, features):
    return {
        "records": len(data),
        "patients": int(data["patient_code"].nunique()),
        "unique_patient_eyes": len(data.drop_duplicates(["patient_code", "eye"])),
        "rows_at_repeated_patient_eyes": int(data.duplicated(["patient_code", "eye"], keep=False).sum()),
        "exact_duplicates": int(data.duplicated().sum()),
        "kmax_below_10_diopters": int(data["kmax_D"].lt(10).sum()) if "kmax_D" in features else None,
        "by_label": {str(k): int(v) for k, v in data["label"].value_counts().items()},
        "missing_measurements": data[features].isna().sum().to_dict(),
        "thinnest_above_central": int((data["pachy_thinnest"] > data["pachy_central"]).sum())
        if {"pachy_thinnest", "pachy_central"} <= set(features) else None,
    }
