from sklearn.tree import DecisionTreeClassifier
import numpy as np

X = np.array([
    [35],
    [45],
    [55],
    [65],
    [75],
    [85]
])

y = np.array([
    0,
    0,
    1,
    1,
    1,
    1
])

model = DecisionTreeClassifier()
model.fit(X, y)

def predict_result(mark):
    result = model.predict([[mark]])[0]
    return "Pass" if result == 1 else "Fail"