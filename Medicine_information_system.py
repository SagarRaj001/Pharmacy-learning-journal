
# PHARMACY MEDICINE INFORMATION SYSTEM


# Step 1: Create medicine database

medicines = {

    "paracetamol": {
        "category": "Analgesic",
        "form": "Tablet",
        "strength": "500 mg",
        "price": 25
    },

    "cetirizine": {
        "category": "Antihistamine",
        "form": "Tablet",
        "strength": "10 mg",
        "price": 15
    },

    "metformin": {
        "category": "Antidiabetic",
        "form": "Tablet",
        "strength": "500 mg",
        "price": 30
    },

    "omeprazole": {
        "category": "Proton Pump Inhibitor",
        "form": "Capsule",
        "strength": "20 mg",
        "price": 40
    },

    "aspirin": {
        "category": "Nsaid",
        "form": "Tablet",
        "strength": "500 mg",
        "price": 30
    }
}


# Step 2: Create search function

def search_medicine(name):

    name = name.lower().strip()

    if name in medicines:

        details = medicines[name]

        print("\n===== MEDICINE DETAILS =====")

        print("Name:", name.title())
        print("Category:", details["category"])
        print("Dosage form:", details["form"])
        print("Strength:", details["strength"])
        print("Illustrative price: Rs.", details["price"])
        print("Total medicines:", len(medicines))

    else:

        print("\nMedicine not found in database.")


# Step 3: Create application menu

while True:

    print("\n===== PHARMACY INFORMATION SYSTEM =====")

    print("1. Search Medicine")
    print("2. Display All Medicines")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":

        medicine_name = input("Enter medicine name: ")

        search_medicine(medicine_name)

    elif choice == "2":

        print("\nAvailable Medicines:")
        print("Total medicines:", len(medicines))
        
        for medicine in medicines:
            print("-", medicine.title())
            
    elif choice == "3":

        print("Thank you for using the system!")
        break

    else:

        print("Invalid choice. Please try again.")
