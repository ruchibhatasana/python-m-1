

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

while True:

    print("\n----- HARDWARE SHOP MENU -----")
    print("1. Sale")
    print("2. Exit")
    print("3. Restock")
    print("4. Report")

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

    elif choice == "3":

        item = input("Enter item name: ")
        units = int(input("Enter units: "))

        if units > 0:

            if item in stock:

                stock[item] = stock[item] + units

                print("Updated Stock:", stock[item])

            else:

                price = int(input("Enter price per unit: "))

                if price > 0:

                    stock[item] = units
                    prices[item] = price

                    print("New item added successfully!")
                    print("Item:", item)
                    print("Updated Stock:", stock[item])
                    print("Price: ₹", prices[item])

                else:
                    print("Invalid price!")

        else:
            print("Invalid units!")

    elif choice == "4":

        print("\n----- HARDWARE STOCK REPORT -----")

        print("\nItems with fewer than 10 units:")

        for item, units in stock.items():

            if units < 10:
                print(item, "-", units)

        print("\nTotal Units:", sum(stock.values()))

        print("\nAll Item Names:")
        print(*stock.keys())

    else:
        print("Invalid choice!")


# OUTPUT TEST:
#
# Sale:
# Hammer - 5
# Total Bill: ₹ 750
# Remaining Stock: 20
#
# Sale:
# Hammer - 500
# Not enough stock
#
# Restock:
# Door Hinge - 40
# Price: ₹ 35
# New item added successfully!
#
# Report:
# Items with fewer than 10 units:
# (No items)
# Total Units: 215
#
# All Item Names:
# Hammer Screwdriver Drill Machine Pliers Wrench
# Measuring Tape Door Hinge
