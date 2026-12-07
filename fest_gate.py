
count = 0

name = input("Enter visitor name (type 'done' to finish): ")

while name != "done":
    count = count + 1

    name = input("Enter visitor name (type 'done' to finish): ")

print("\n----- COLLEGE FEST ENTRY REPORT -----")
print("Total visitors entered:", count)