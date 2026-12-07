
menu = [
    "Veg Sandwich",
    "Masala Dosa",
    "Paneer Pizza",
    "Veg Burger",
    "Pav Bhaji",
    "Manchurian",
    "Samosa",
    "Cold Coffee"
]

prices = [40, 60, 120, 80, 70, 90, 20, 50]

count = 0

for dish in menu:
    count = count + 1
    print(str(count) + ". " + dish)

total = 0
costly_count = 0

for price in prices:
    total = total + price

    if price > 60:
        costly_count = costly_count + 1

print("\nTotal Price: ₹" + str(total))
print("Dishes costing more than ₹60: " + str(costly_count))