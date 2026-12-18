
print("===== PHARMACY BILL CALCULATOR =====")

medicine = input("Enter medicine name: ")

price = float(input("Enter price per strip: "))

quantity = int(input("Enter quantity: "))

total = price * quantity

print("\n===== YOUR BILL =====")
print("Medicine:", medicine)
print("Price per strip: Rs.", price)
print("Quantity:", quantity)
print("Total amount: Rs.", total)
