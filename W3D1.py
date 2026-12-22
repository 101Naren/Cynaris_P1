import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
%matplotlib inline
from sklearn.preprocessing import LabelEncoder, OneHotEncoder
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score

companies = pd.read_csv("C:\Users\pushp\Desktop\Projects\Cynaris_Internship\Cynaris_P1\coaster_db.csv")
X = companies.iloc[:, :-1].values
Y = companies.iloc[:, 4].values

companies.head()

sns.heatmap(companies.corr())

labelencoder = LabelEncoder()
X[:,3] = labelencoder.fit_transform(X[:,3])
onehotencoder = OneHotEncoder(categorical_features = [3])
X = onehotencoder.fit_transform(X).toarray
print(X)

X = X[:,1]

X_train, X_test, Y_train, Y_test, = train_test_split(X,Y, test_size = 0.2, random_state = 0)

regressor = LinearRegression()
regressor.fit(X_train, Y_train)

Y_pred = regressor.predict(X_test)
print(Y_pred)

print(regressor.coef_)

print(regressor.intercept_)

r2_score(Y_test, Y_pred)