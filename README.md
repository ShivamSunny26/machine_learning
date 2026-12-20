# Machine Learning & Python Practice

A collection of beginner-friendly Python notebooks and scripts covering **Pandas fundamentals** and introductory **machine-learning classification** with the Iris dataset.

This repository is a learning workspace: it contains small experiments rather than one packaged application.

## What’s included

| File | Purpose |
| --- | --- |
| `KNN_model.ipynb` | Trains a K-Nearest Neighbors classifier on the Iris dataset and reports test accuracy. |
| `decision_tree.ipynb` | Trains a Decision Tree classifier on the same Iris train/test split and reports test accuracy. |
| `iris.py` | Loads the built-in Iris dataset, creates a train/test split, scales the features, and exposes the shared data variables used by both model notebooks. |
| `panda.ipynb` | Practice exercises for Pandas Series, NumPy arrays, loops, strings, and basic Python functions. |
| `iris_data.py` | An additional Iris dataset experiment; currently unfinished and not required by the model notebooks. |

## Machine-learning workflow

The two classification notebooks use scikit-learn’s built-in Iris dataset, so no external CSV download is needed.

1. Load the Iris dataset.
2. Split the features and labels into training and test sets.
3. Standardize the features using a scaler fitted only on the training data.
4. Train a classifier.
5. Predict the test labels and calculate accuracy.

The current notebook outputs show **0.88 accuracy for KNN** and **0.93 for the Decision Tree**. These are the saved outputs in the notebooks, not a guarantee that every run or configuration will produce the same result.

## Tech stack

- Python
- Jupyter Notebook
- NumPy
- Pandas
- scikit-learn

## Getting started

### 1. Clone the repository

```bash
git clone https://github.com/ShivamSunny26/machine_learning.git
cd machine_learning
```

### 2. Create and activate a virtual environment

**Windows (PowerShell):**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install the learning dependencies

```bash
python -m pip install --upgrade pip
python -m pip install numpy pandas scikit-learn jupyter
```

### 4. Start Jupyter

```bash
jupyter notebook
```

Open `KNN_model.ipynb`, `decision_tree.ipynb`, or `panda.ipynb` from the Jupyter file browser.

Run the model notebooks from top to bottom. They import the shared dataset preparation variables from `iris.py`, so keep that file in the repository root.

## Notes and current limitations

- The notebooks are independent practice exercises, not a production-ready ML application.
- The model notebooks currently use default classifier settings and a single train/test split. Their accuracy values should not be treated as a robust model comparison.
- `iris_data.py` is an unfinished experiment and is not part of the documented notebook workflow.
- The current `requirements.txt` still lists Flask and MySQL dependencies from an earlier project version. The commands above install the packages needed for the notebooks. The dependency file should be updated if you want one-command environment setup.
- Python cache files such as `__pycache__/` and `*.pyc` should remain untracked.

## Future improvements

- Add clear explanations and markdown sections to each notebook.
- Compare models using a consistent evaluation process and additional metrics.
- Add reproducible experiments with fixed random seeds and documented parameters.
- Clean up or remove unfinished exercises as the learning collection evolves.

## Author

**Shivam Kumar**

- GitHub: [@ShivamSunny26](https://github.com/ShivamSunny26)
