import matplotlib.pyplot as plt
import numpy as np
from sklearn.linear_model import LogisticRegression

X = np.array([100,120,150,170,200,202,200,203,205,210,215,250,270,300,305,310])
Y = np.array([1,1,1,1,1,1,1,0,1,0,0,0,0,0,0,0])

plt.scatter(X,Y)
plt.title("Testing")
plt.xlabel = ("X-axis")
plt.ylabel = ("Y-axis")

logreg = LogisticRegression(C=1.0, solver="lbfgs", multi_class="ovr")
X = x.reshape(-1,1)
logreg.fit(X,y)

print(logreg.predict([[110]]))
print(logreg.predict([[275]]))
