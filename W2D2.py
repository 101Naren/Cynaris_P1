#Feature scaling:Basically balances 2 numerical ranges so that one feature doesn't unfairly dominate another.

#A) Feature: An individual input variable or column in the dataset that the ML model uses to make prediction.

#) Types:
# A. Normalization: Min-Max scaling, converts value into ranges. X' = X-Xmin/ Xmax-Xmin
# B. Standardization: Z-Score scaling, Transforms values based on their mean and standard deviation. X' = X-mu/alpha

import pandas as pd
import numpy as np

data = pd.DataFrame({
    'age': [5,10,15,20,25,30],
    'iq': [20000, 30000,40000,250000,60000,50000],
    'target': np.random.normal(0,1,6)

})

print(data)

X = data.iloc[:,:-1]
Y = data.iloc[:,-1]

from sklearn.model_selection import train_test_split
X_train, X_test, Y_train, Y_test = train_test_split)(X,Y, test_size = 0.2, random_state=1)

print(X_train)

from sklearn.preprocessing import MinMaxScaler

scaler = MinMaxScaler()

X_train = scaler.fit_transform(X_train)
X_test = scalr.transform(X_test)

print(X_train)

from sklearn.preprocessing import StandardScaler

scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

print(X_train)