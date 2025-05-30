import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score 
from sklearn.datasets import load_iris

# Load the datasets 
data = load_iris()
 
print(data.head())