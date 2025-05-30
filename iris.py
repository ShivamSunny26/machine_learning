import pandas as pd
import numpy as np
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score

# Load the datasets
data = load_iris()
x =data.data
y =data.target

# Split the data for training and testing
x_train, x_test, y_train, y_test = train_test_split(x,y, test_size=0.4, random_state=41)

#StandardScaler
scaler =StandardScaler()
x_train = scaler.fit_transform(x_train)
x_test = scaler.transform(x_test)
