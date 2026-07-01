import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

# Read dataset from system
df = pd.read_csv(r'D:\Gen AI & Agentic AI\22nd - MLR model intro & complete SLR code\21st- slr with streamlit\Salary_Data.csv')

# Split dataset into dependent & independent variable
X = df.iloc[:,0].values 
Y = df.iloc[:,1].values

# Split the data into testing & training data
from sklearn.model_selection import train_test_split

X_train,X_test,Y_train,Y_test = train_test_split(X,Y,test_size=0.2, random_state = 0)
X_train = X_train.reshape(-1,1)
X_test = X_test.reshape(-1,1)
Y_train = Y_train.reshape(-1,1)
Y_test = Y_test.reshape(-1,1)


# Build the SLR Model
from sklearn.linear_model import LinearRegression

regressor = LinearRegression()
regressor.fit(X_train,Y_train)


import pickle

# Save the trained model to disk
filename = 'simple_linear_regression_model.pkl'

# Open a file in write-binary mode and dump the model
with open(filename, 'wb') as file:
    pickle.dump(regressor, file)

print("Model has been pickled and saved as simple_linear_regression_model.pkl")
