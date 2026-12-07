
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
                print("Price: ₹", prices[item])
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

    else:
        print("Invalid choice!")