"""Load a saved Iris classifier and predict a flower species."""
from __future__ import annotations

import argparse
from pathlib import Path

import joblib
from sklearn.datasets import load_iris

DEFAULT_MODEL = Path("artifacts/decision_tree.joblib")

def predict_species(features: list[float], model_path: Path = DEFAULT_MODEL) -> str:
    if len(features) != 4:
        raise ValueError("Provide exactly four measurements: sepal length, sepal width, petal length, petal width.")
    if not model_path.exists():
        raise FileNotFoundError(f"Model not found at {model_path}. Train models first with: python train_models.py --save-models")
    model = joblib.load(model_path)
    prediction = int(model.predict([features])[0])
    return str(load_iris().target_names[prediction])

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("measurements", nargs=4, type=float, metavar=("SEPAL_LENGTH", "SEPAL_WIDTH", "PETAL_LENGTH", "PETAL_WIDTH"))
    parser.add_argument("--model", type=Path, default=DEFAULT_MODEL)
    args = parser.parse_args()
    print(predict_species(args.measurements, args.model))
