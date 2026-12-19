import pandas as pd

data = {
    "Medicine": [
        "Paracetamol",
        "Cetirizine",
        "Metformin",
        "Omeprazole",
        "Aspirin"
    ],

    "Category": [
        "Analgesic",
        "Antihistamine",
        "Antidiabetic",
        "PPI",
        "NSAID"
    ],

    "Price": [25, 15, 30, 40, 30]
}

df = pd.DataFrame(data)

print(df)
print("Average price:",df["Price"].mean())
max_index = df["Price"].idxmax()

print("Medicine of maximum price :", df.loc[max_index, "Medicine"])
print("Price:", df.loc[max_index, "Price"])
print("Meds having price more than 25:")
print(df[df["Price"] > 25])
