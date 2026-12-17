from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metric import accuracy_score
from sklearn.model_selection import cross_val_score
from sklearn.ensemble import RandomForestClassifier
from sklearn.datasets import load_iris
from sklearn.model_selection import StratifiedKFold, cross_val_score
from sklearn.model_selection import GridSearchCV
X, y = load_iris(return_X_y = True)

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size = 0.2, random_state = 42, stratify = y
)

model = RandomForestClassifier(random_state = 42)
model.fit(X_train, y_train)

y_pred = model.predict(X_test)
print("Accuracy(Train/Test split): ", accuracy_score(y_test, y_pred))

X, y = load_iris(return_X_y = True)

model = RandomForestClassifier(random_state = 42)

cv_scores = cross_val_score(model, X, y, cv=5, scoring ='accuracy')

print("Cross-validation Scores: ", cv_scores)
print("Average Accuracy(5-fold CV): ", cvscores_mean())

skf = StratifiedKFold(n_splits = 5, shuffle = True, random_state = 42)
cv_scores = cross_val_score(model, X, y, cv = skf, scoring = 'accuracy')
print("Stratified 5-Fold CV Scores: ", cv_scores)
print("Average AccuracyL ", cv_scores.mean())

param_grid = {
    'n_estimators': [50, 100, 150]
    'max_depth': [None, 3,5]

}

grid_search = GridSearchCV(
    estimator = model,
    param_grid = param_grid,
    cv = 5,
    scoring = 'accuracy'
)

grid_search.fit(X,y)
print("Best Params: ", grid_search.best_params_)
print("Best CV Score: ", gird_search.best_score_)
