
students = {
    "Riya": (85, 90, 78, 88),
    "Aarav": (76, 82, 91, 80),
    "Meera": (95, 89, 92, 96),
    "Karan": (70, 75, 80, 85),
    "Priya": (88, 92, 84, 90)
}

def get_total(marks):
    total = 0

    for mark in marks:
        total += mark

    return total


for name, marks in students.items():
    total = get_total(marks)
    print(name + ": " + str(total))


# Output:
# Riya: 341
# Aarav: 329
# Meera: 372
# Karan: 310
# Priya: 354
