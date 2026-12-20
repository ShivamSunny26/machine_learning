"""Train and evaluate baseline Iris classifiers."""
from __future__ import annotations

import argparse
from pathlib import Path

import joblib
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.model_selection import cross_val_score
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier

from iris import RANDOM_STATE, split_iris_data

ARTIFACT_DIR = Path("artifacts")

def build_models():
    """Return four comparable baselines with scaling where appropriate."""
    return {
        "K-Nearest Neighbors": Pipeline([
            ("scaler", StandardScaler()),
            ("classifier", KNeighborsClassifier(n_neighbors=5)),
        ]),
        "Logistic Regression": Pipeline([
            ("scaler", StandardScaler()),
            ("classifier", LogisticRegression(max_iter=1000, random_state=RANDOM_STATE)),
        ]),
        "Decision Tree": Pipeline([
            ("classifier", DecisionTreeClassifier(random_state=RANDOM_STATE, max_depth=4)),
        ]),
        "Random Forest": Pipeline([
            ("classifier", RandomForestClassifier(n_estimators=200, random_state=RANDOM_STATE)),
        ]),
    }

def evaluate_models(save_models: bool = False) -> pd.DataFrame:
    X_train, X_test, y_train, y_test = split_iris_data()
    rows = []
    for name, model in build_models().items():
        model.fit(X_train, y_train)
        predictions = model.predict(X_test)
        cv_scores = cross_val_score(model, X_train, y_train, cv=5, scoring="accuracy")
        rows.append({
            "model": name,
            "test_accuracy": accuracy_score(y_test, predictions),
            "cv_accuracy_mean": cv_scores.mean(),
            "cv_accuracy_std": cv_scores.std(),
        })
        print(f"\n{name}")
        print(classification_report(y_test, predictions, target_names=["setosa", "versicolor", "virginica"], zero_division=0))
        print("Confusion matrix:")
        print(confusion_matrix(y_test, predictions))
        if save_models:
            ARTIFACT_DIR.mkdir(parents=True, exist_ok=True)
            safe_name = name.lower().replace(" ", "_").replace("-", "")
            joblib.dump(model, ARTIFACT_DIR / f"{safe_name}.joblib")
    results = pd.DataFrame(rows).sort_values("test_accuracy", ascending=False)
    print("\nModel comparison:")
    print(results.to_string(index=False, float_format=lambda value: f"{value:.3f}"))
    return results

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--save-models", action="store_true", help="Save fitted models under artifacts/.")
    args = parser.parse_args()
    evaluate_models(save_models=args.save_models)
