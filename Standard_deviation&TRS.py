import pandas as pd

data = {
    "Patient": ["P1", "P2", "P3", "P4", "P5"],
    "Before": [180, 190, 170, 200, 160],
    "After": [150, 160, 145, 165, 140]
}

df = pd.DataFrame(data)

# Calculate change
df["Change"] = df["Before"] - df["After"]

# Calculate percentage change
df["Percentage_Change"] = (
    df["Change"] / df["Before"]
) * 100

print(df)

print("===== TREATMENT RESPONSE SUMMARY =====")

print("Mean glucose before:",
      df["Before"].mean())

print("Mean glucose after:",
      df["After"].mean())

print("Mean reduction:",
      df["Change"].mean())

print("Average percentage reduction:",
      df["Percentage_Change"].mean())

print("Standard deviation of reduction:",
      df["Change"].std())
import matplotlib.pyplot as plt

plt.plot(df["Patient"], df["Before"],
         marker="o", label="Before treatment")

plt.plot(df["Patient"], df["After"],
         marker="o", label="After treatment")

plt.xlabel("Patients")
plt.ylabel("Glucose (mg/dL)")

plt.title("Glucose Levels Before and After Treatment")

plt.legend()
plt.grid(True)

plt.show()
df["Response"] = df["Percentage_Change"].apply(
    lambda x: "Responder" if x >= 15 else "Non-responder"
)

print(df[["Patient", "Percentage_Change", "Response"]])

print("\nResponse summary:")
print(df["Response"].value_counts())
