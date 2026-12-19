data = {
    "Medicine": [
        "Paracetamol",
        "Cetirizine",
        "Metformin",
        "Omeprazole",
        "Aspirin"
    ],

    "Price": [25, 15, 30, 40, 30],

    "Category": [
        "Analgesic",
        "Antihistamine",
        "Antidiabetic",
        "PPI",
        "NSAID"
    ]
}

df = pd.DataFrame(data)

print(df.head())
print(df.shape)
print(df.describe())
plt.bar(df["Medicine"], df["Price"])

plt.xlabel("Medicine")
plt.ylabel("Price (Rs.)")

plt.title("Medicine Price Comparison")

plt.xticks(rotation=45)

plt.show()
