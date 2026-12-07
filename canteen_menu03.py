
board_name = "Sunshine College Canteen"

vowel_count = 0
space_count = 0

for letter in board_name:
    if letter in "aeiouAEIOU":
        vowel_count = vowel_count + 1

    if letter == " ":
        space_count = space_count + 1

print("\n----- CANTEEN BOARD DETAILS -----")
print("Board Name:", board_name)
print("Total Vowels:", vowel_count)
print("Total Spaces:", space_count)


# OUTPUT:
# 1. Veg Sandwich
# 2. Masala Dosa
# 3. Paneer Pizza
# 4. Veg Burger
# 5. Pav Bhaji
# 6. Manchurian
# 7. Samosa
# 8. Cold Coffee
#
# Total Price: ₹530
# Dishes costing more than ₹60: 5
#
# ----- WEEKLY OFFER SLIP -----
# Day 1: ₹10 off
# Day 2: ₹15 off
# Day 3: ₹20 off
# Day 4: ₹25 off
# Day 5: ₹30 off
# Day 6: ₹35 off
#
# ----- CANTEEN BOARD DETAILS -----
# Board Name: Sunshine College Canteen
# Total Vowels: 10
# Total Spaces: 2