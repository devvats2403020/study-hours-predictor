import numpy as np
from sklearn.linear_model import LinearRegression
import joblib

# dataset
hours = np.array([1,2,3,4,5,6,7,8]).reshape(-1,1)
scores = np.array([35,42,50,60,68,75,82,90])

# train model
model = LinearRegression()
model.fit(hours, scores)

# save model
joblib.dump(model, "model.pkl")

print("Model saved")
