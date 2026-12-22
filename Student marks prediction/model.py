
import numpy as np
from sklearn.linear_model import LinearRegression

hours = np.array([
    [1], [2], [3], [4], [5],
    [6], [7], [8], [9], [10]
])

marks = np.array([
    10, 20, 30, 40, 50,
    60, 70, 80, 90, 100
])

model = LinearRegression()

model.fit(hours, marks)

def predict_marks(study_hours):

    prediction = model.predict([[study_hours]])

    return round(float(prediction[0]), 2)
