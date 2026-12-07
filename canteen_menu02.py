
print("\n----- WEEKLY OFFER SLIP -----")

discount = 10

for day in range(1, 7):
    print("Day " + str(day) + ": ₹" + str(discount) + " off")
    discount = discount + 5