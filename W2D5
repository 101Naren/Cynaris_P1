from sklearn.datasets import load_wine
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.pipeline import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import PolynomialFeatures
from sklearn.feature_selection import SelectKBest, f_classif
import pandas as pd
import numpy as np
import joblib
data = load_wine()
X = pd.DataFrame(data.dta, columns = data.feature_names)
print(X)

Y = pd.Series(data.target, name="target")
Y.unique()

X_train, X_test, Y_train, Y_test = train_test_split(X,Y, test_size = 0.2, stratify = Y)
print(X_train.shape)

simple_pipeline = Pipeline([
    ("scaler", StandardScaler()),
    ("clf", LogisticRegression())
]
)

simple_pipeline.fit(X_train, Y_train)
simple_pipeline.score(X_test, Y_test)

piplin = Pipeline([
    ("imputer", SimpleImputer(strategy="mean")),
    ("scaler", StandardScaler()),
    ("poly", PolynomialFeatures(degree = 2, include_bias = False)),
    ("select", selectKBest(score_func = f_classif, k = 10)),
    ("clf",LogisticRegression())
])

pipeline.fit(X_train, Y_train)
pipeline.score(X_test,Y_test)

joblib.dump(pipeline,"wine_classifier_pipeline.pkl")
loaded_pipeline = joblib.load("wine_classifier_pipeline.pkl")
 loaded_pipeline.predict(X.iloc[[123]])