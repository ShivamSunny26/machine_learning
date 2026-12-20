from train_models import build_models, evaluate_models

def test_four_baseline_models_are_available():
    models = build_models()
    assert set(models) == {
        "K-Nearest Neighbors",
        "Logistic Regression",
        "Decision Tree",
        "Random Forest",
    }

def test_model_comparison_returns_expected_metrics():
    results = evaluate_models()
    assert len(results) == 4
    assert {"model", "test_accuracy", "cv_accuracy_mean", "cv_accuracy_std"} <= set(results.columns)
    assert results["test_accuracy"].between(0, 1).all()
    assert results["cv_accuracy_mean"].between(0, 1).all()
