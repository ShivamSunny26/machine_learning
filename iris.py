"""Shared data-loading helpers for the Iris classification project."""
from __future__ import annotations

import pandas as pd
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split

RANDOM_STATE = 41
TEST_SIZE = 0.20

def load_iris_data(as_frame: bool = False):
    """Load the complete 150-row Iris dataset bundled with scikit-learn."""
    return load_iris(as_frame=as_frame)

def get_iris_frame() -> pd.DataFrame:
    """Return features and target in one readable DataFrame."""
    dataset = load_iris(as_frame=True)
    frame = dataset.data.copy()
    frame["species"] = dataset.target.map(dict(enumerate(dataset.target_names)))
    return frame

def split_iris_data(test_size: float = TEST_SIZE, random_state: int = RANDOM_STATE):
    """Create a reproducible, stratified train/test split."""
    dataset = load_iris()
    return train_test_split(
        dataset.data,
        dataset.target,
        test_size=test_size,
        random_state=random_state,
        stratify=dataset.target,
    )

if __name__ == "__main__":
    data = get_iris_frame()
    print(f"Dataset shape: {data.shape}")
    print(data.head())
    print("\nClass distribution:")
    print(data["species"].value_counts().sort_index())
