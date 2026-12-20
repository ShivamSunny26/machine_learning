# Machine Learning & Python Practice

A reproducible beginner project covering Python, NumPy, Pandas and supervised classification with the **Iris dataset**. It includes exploratory data analysis, four classification baselines, evaluation metrics, automated tests and a saved-model prediction example.

> **Dataset:** the 150-row Iris dataset bundled with scikit-learn. No external CSV download is required.

## Project contents

| Path | Purpose |
| --- | --- |
| `iris.py` | Loads Iris data, creates a DataFrame and makes a stratified train/test split. |
| `iris_eda.ipynb` | Exploratory analysis: data quality, class balance, distributions, pairplots and correlations. |
| `KNN_model.ipynb` | KNN training, scaling pipeline, classification report, cross-validation and confusion matrix. |
| `decision_tree.ipynb` | Decision Tree training, metrics, confusion matrix and tree visualization. |
| `panda.ipynb` | Deterministic Python, NumPy and Pandas exercises. |
| `train_models.py` | Trains and compares KNN, Logistic Regression, Decision Tree and Random Forest. |
| `predict.py` | Loads a saved model and predicts a species from four measurements. |
| `tests/` | Automated checks for dataset handling, model evaluation and prediction input validation. |

## Dataset overview

The dataset contains 150 flower samples, four numeric measurements and three balanced classes:

- **Features:** sepal length, sepal width, petal length and petal width (centimeters).
- **Target classes:** setosa, versicolor and virginica.
- **Rows per class:** 50.
- **Missing values:** none in the built-in dataset.

## Setup

Python 3.10 or newer is recommended.

```bash
git clone https://github.com/ShivamSunny26/machine_learning.git
cd machine_learning
python -m venv .venv
```

Activate the environment:

**Windows PowerShell**
```powershell
.\.venv\Scripts\Activate.ps1
```

**macOS / Linux**
```bash
source .venv/bin/activate
```

Install dependencies:

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Run the project

### Explore the dataset

```bash
python iris.py
```

### Train and evaluate all four models

```bash
python train_models.py
```

The comparison includes held-out test accuracy and mean/std of 5-fold cross-validation accuracy on the training data. Each model also prints precision, recall, F1-score and a confusion matrix.

### Save models and make a prediction

```bash
python train_models.py --save-models
python predict.py 5.1 3.5 1.4 0.2
```

The prediction command uses the saved Decision Tree by default. Generated model files are stored in `artifacts/` and intentionally excluded from Git.

### Run notebooks

```bash
jupyter notebook
```

Run `iris_eda.ipynb`, `KNN_model.ipynb`, `decision_tree.ipynb` or `panda.ipynb` from top to bottom.

### Run tests

```bash
pytest -q
```

GitHub Actions runs the test suite on pushes and pull requests to `main`.

## Models included

- **KNN:** distance-based classifier with training-only standardization.
- **Logistic Regression:** linear classification baseline with standardized features.
- **Decision Tree:** interpretable tree model with a fixed maximum depth.
- **Random Forest:** ensemble of decision trees with a fixed random seed.

## Methodology and responsible interpretation

- A stratified, reproducible 80/20 train/test split preserves class proportions.
- Scaling is inside Pipelines for KNN and Logistic Regression, so the scaler is fitted on training data only.
- Decision Tree and Random Forest use raw feature values; scaling is not required for tree splits.
- Cross-validation is performed on the training set. The held-out test set is not used for model selection.
- Accuracy alone is insufficient; inspect class-level precision, recall, F1-score and the confusion matrix.
- Iris is a small, clean, well-known teaching dataset. Results on it do not demonstrate performance on messy real-world data or prove production readiness.

## Limitations and next steps

This is an educational classification project, not a deployed production service. A stronger real-world portfolio project would require a domain-relevant dataset, data-quality checks, thoughtful EDA, baseline comparisons, validation on representative data and a clear explanation of business impact.

## Author

**Shivam Kumar** · [GitHub](https://github.com/ShivamSunny26)
