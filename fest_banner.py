
rows = int(input("Enter number of rows (1 to 8): "))

if rows >= 1 and rows <= 8:

    print("\nRight-Angled Star Triangle")

    i = 1
    while i <= rows:
        j = 1
        while j <= i:
            print("*", end="")
            j = j + 1

        print()
        i = i + 1

    print("\nInverted Star Triangle")

    i = rows
    while i >= 1:
        j = 1
        while j <= i:
            print("*", end="")
            j = j + 1

        print()
        i = i - 1

else:
    print("Invalid input! Please enter rows between 1 and 8.")


# OUTPUT (Input: 4)
#
# Right-Angled Star Triangle
# *
# **
# ***
# ****
#
# Inverted Star Triangle
# ****
# ***
# **
# *