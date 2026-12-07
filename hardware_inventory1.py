
stock = {
    "Hammer": 25,
    "Screwdriver": 40,
    "Drill Machine": 15,
    "Pliers": 30,
    "Wrench": 50,
    "Measuring Tape": 20
}

prices = {
    "Hammer": 150,
    "Screwdriver": 80,
    "Drill Machine": 2500,
    "Pliers": 120,
    "Wrench": 200,
    "Measuring Tape": 100
}

print("HARDWARE SHOP INVENTORY")

for item, units in stock.items():
    print(item, "\t", units)

while True:
    print("\n1. Sale")
    print("2. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":

        item = input("Enter item name: ")

        if item in stock:

            quantity = int(input("Enter quantity: "))

            if quantity > 0 and quantity <= stock[item]:

                stock[item] = stock[item] - quantity

                bill = quantity * prices[item]

                print("\n----- SALES BILL -----")
                print("Item:", item)
                print("Quantity:", quantity)
                print("Price per unit: ₹", prices[item])
                print("Total Bill: ₹", bill)
                print("Remaining Stock:", stock[item])

            else:
                print("Not enough stock")

        else:
            print("Not available")

    elif choice == "2":
        print("Thank you! Visit Again.")
        break

    else:
        print("Invalid choice!")