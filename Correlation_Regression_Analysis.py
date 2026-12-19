import pandas as pd
import matplotlib.pyplot as plt
data = {
    "Dose": [10, 20, 30, 40, 50, 60],
    "Glucose_Reduction": [5, 12, 15, 25, 28, 35]
}

df = pd.DataFrame(data)

print(df)
correlation = df["Dose"].corr(
    df["Glucose_Reduction"]
)

print("Correlation:", correlation)
plt.scatter(
    df["Dose"],
    df["Glucose_Reduction"]
)

plt.xlabel("Drug Dose (mg)")
plt.ylabel("Glucose Reduction (mg/dL)")
plt.title("Drug Dose vs Glucose Reduction")

plt.grid(True)
plt.show()

from scipy.stats import linregress

result = linregress(
    df["Dose"],
    df["Glucose_Reduction"]
)

print("Slope:", result.slope)
print("Intercept:", result.intercept)
print("R-squared:", result.rvalue**2)

dose = 45

predicted = (
    result.slope * dose
    + result.intercept
)

print("Predicted glucose reduction:", predicted)

from scipy.stats import linregress
import matplotlib.pyplot as plt

# Create regression line
predicted = result.slope * df["Dose"] + result.intercept

# Plot actual observations
plt.scatter(df["Dose"], df["Glucose_Reduction"],
            label="Actual Data")

# Plot regression line
plt.plot(df["Dose"], predicted,
         color="red", label="Regression Line")

plt.xlabel("Dose (mg)")
plt.ylabel("Glucose Reduction (mg/dL)")
plt.title("Linear Regression: Dose vs Glucose Reduction")

plt.grid(True)
plt.show()
