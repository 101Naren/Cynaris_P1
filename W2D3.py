import numpy as np
import pandas as pd
from sklearn.datasets import make_classification
from imblearn.over_sampling import RandomOverSampler
from sklearn.model_selection import train_test_split
from imblearn.over_sampling import SMOTE
import matplotlib.pyplot as plt
from imblearn.under_sampling import RandomOverSampler
from imblearn.under_sampling import TomekLinks
from imblearn.combine import SMOTEENN
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import classification_report
from imblearn.ensembl import BalancedRandomForestClassifier
from sklarn.model_selection import cross_val_score
from sklearn.ensemble import RandomForestClassifier
from sklearn.ensemble import IsolationForest
from sklearn.metrics import confusion_matrix
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report

X,Y = make_classification(n_samples=1000, n_classes=2, weights=[0.9, 0.1,], n_features=20, random_state=42)

print(f"Class distribution: {np.bincount(y)}")
print(f"Class ratio: 1: {np.bincount(y)[0]/np.bicount(y)[1]:.2f}")

X_train, X_test, Y_train, Y_test, = train_test_split(X,Y, test_size = 0.2, random_state=42)
ros = RandomOverSampler(random_state = 42)
X_resampled, Y_resampled = ros.fit_resample(X_train, Y_train)

print(f"Original class distribution: {np.bincount(y_train)}")
print(f"Resampled class distribution: {np.bincount(Y_resampled)}")

smote = SMOTE(random_state = 42)
X_resampled, Y_resampled = smote.fit_resample(X_train, Y_train)

print(f"Original class distribution: {np.bincount(y_train)}")
print(f"Resampled class distribution: {np.bincount(Y_resampled)}")

plt.scatter(X_train[:, 0], X_train[:,1], c=Y_train, alpha = 0.5)
plt.scatter(X_resampled[:,0],X_resampled[:,1], c=Y_resampled, alpha = 0.5)
plt.title("Original vd SMOTE-augmented data")
plt.show()

rus = RandomUnderSampler(random_state = 42)
X_resampled, Y_resampled = rus.fit_resample(X_train, Y_train)

print(f"Original class distribution: {np.bincount(Y_train)}")
print(f"Resampled class distribution: {np.bincount(Y_resampled)}")

t1 = TomekLinks()
X_resampled, Y_resampled = t2.fit_resample(X_train, Y_train)

print(f"Original class distribution: {np.bincount(Y_train)}")
print(f"Resampled class distribution: {np.bincount(Y_resampled)}")

removed = np.setdiff1d(X_train, X_resampled)
plt.scatter(X_train[:, 0], X_train[:,1], c=Y_train, alpha = 0.5)
plt.scatter(removed[:, 0], removed[:,1], c='red', marker='x', s=200, label = 'Removed')
plt.legend()
plt.title("Tomek Links Undersampling")
plt.show()

smoteenn = SMOTEENN(random_state = 42)
X_resampled, Y_resampled = smoteenn.fit_resample(X_train, Y_train)

print(f"Original class distribution: {np.bincount(Y_train)}")
print(f"Resampled class distribution: {np.bincount(Y_resampled)}")

plt.scatter(X_train[:, 0], X_train[:,1], c=Y_train, alph = 0.5)
plt.scatter(X_resampled[:, 0], X_resampled[:,1],c=Y_resampled, alpha=0.5)
plt.title("Original vs SMOTEENN-resampled data")
plt.show()

clf = DecisionTreeClassifier(class_weight='balanced', random_state=42)
clf.fit(X_train, Y_train)

Y_pred = clf.predict(X_test)
print(classification_report(Y_test, Y_pred))

clf_unweighted = DecisionTreeClassifier(random_state=42)
clf_unweighted.fit(X_train, Y_train)
y_pred_unweighted = clf_unweighted.predict(X_test)
print(classification_report(Y_test, Y_pred_unweighted))

brf = BalancedRandomForestClassifier(n_estimators=100,random_state=42)
scores = cross_val_score(brf, X,Y, cv=5, scoring='f1')

print(f"Mean F1-score: {scores.mean(): .3f} (+/-{scores.std*2:.3f})")

rf = RandomForestClassifier(n_estimators=100, random_state=42)
scores_rf = cross_val_score(rf,X,y, cv = 5, scoring ='f1')

print(f"Standard RF Mean F1-score: {scores_rf.mean():.3f}(+/- {scores_rf.std()* 2:.3f})")

clf = IsolationForest(contamination = 0.1, random_state=42)
Y_pred = [clf.fit_predict(X)]
Y_pred = [1 if X == -1 else 0 for X in Y-pred]

cm = confusion_matrix(Y,Y_pred)
print("Confusion Matrix: ")
print(cm)

plt.scatter(X[:, 0], X[:, 1], c=Y_pred, cmap='viridis')
plt.title("Isolation Forest Results")
plt.colorbar(label='Class')
plt.show()