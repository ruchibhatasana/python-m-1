
stock = {
    "Hammer": 25,
    "Screwdriver": 40,
    "Drill Machine": 15,
    "Pliers": 30,
    "Wrench": 50,
    "Measuring Tape": 20
}

print("HARDWARE SHOP INVENTORY")
print("-------------------------")

for item, units in stock.items():
    print(item, "\t", units)