import numpy as np
import pytest

from iris import get_iris_frame, load_iris_data, split_iris_data
from predict import predict_species

def test_dataset_contains_all_150_rows_and_four_features():
    dataset = load_iris_data()
    assert dataset.data.shape == (150, 4)
    assert len(dataset.target) == 150

def test_dataframe_has_species_column_and_no_missing_values():
    frame = get_iris_frame()
    assert frame.shape == (150, 5)
    assert frame.isna().sum().sum() == 0
    assert set(frame["species"]) == {"setosa", "versicolor", "virginica"}

def test_split_is_stratified_and_reproducible():
    first = split_iris_data()
    second = split_iris_data()
    assert first[0].shape == (120, 4)
    assert first[1].shape == (30, 4)
    for left, right in zip(first, second):
        np.testing.assert_array_equal(left, right)

def test_predict_requires_four_measurements():
    with pytest.raises(ValueError):
        predict_species([5.1, 3.5, 1.4])
