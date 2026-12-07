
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

# Print menu using for loop and counter
count = 0

for dish in menu:
    count = count + 1
    print(str(count) + ". " + dish)