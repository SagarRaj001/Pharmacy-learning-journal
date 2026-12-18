
def calculate_bill(price, quantity):
    return price * quantity

def check_stock(stock):
    if stock > 0:
        return "Medicine available"
    else:
        return "Medicine out of stock"

print("=== PHARMACY SYSTEM ===")

medicine = input("Medicine name: ")
price = float(input("Price per strip: "))
quantity = int(input("Quantity: "))
stock = int(input("Available stock: "))

total = calculate_bill(price, quantity)

print("\n=== BILL DETAILS ===")
print("Medicine:", medicine)
print("Total bill: Rs.", total)
print("Stock status:", check_stock(stock))
