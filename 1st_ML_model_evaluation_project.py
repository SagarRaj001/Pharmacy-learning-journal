import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)
data = {
    "Dose": [10,20,30,40,50,60,15,25,35,45,55,65,20,30,40,50,60,70,25,35],
    "Age": [25,30,35,40,45,50,28,33,38,43,48,53,29,34,39,44,49,54,31,36],
    "Weight": [55,60,65,70,75,80,58,63,68,73,78,83,57,62,67,72,77,82,59,64],
    "Glucose_Reduction": [8,13,17,24,28,34,11,15,21,25,31,36,12,18,23,29,33,39,14,20]
}

df = pd.DataFrame(data)
X = df[["Dose", "Age", "Weight"]]

y = df["Glucose_Reduction"]
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)
model = LinearRegression()

model.fit(X_train, y_train)

y_pred = model.predict(X_test)

print("Actual values:")
print(y_test.values)

print("Predicted values:")
print(y_pred)
mae = mean_absolute_error(y_test, y_pred)

mse = mean_squared_error(y_test, y_pred)

r2 = r2_score(y_test, y_pred)

print("MAE:", mae)
print("MSE:", mse)
print("R-squared:", r2)

comparison = pd.DataFrame({
    "Actual": y_test.values,
    "Predicted": y_pred
})

print(comparison)
