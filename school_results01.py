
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

def get_grade(percentage):
    if percentage >= 75:
        return "A"
    elif percentage >= 60:
        return "B"
    elif percentage >= 40:
        return "C"
    else:
        return "F"


def get_result(marks):
    total = get_total(marks)
    percentage = (total / 400) * 100
    grade = get_grade(percentage)

    return total, percentage, grade


for name, marks in students.items():
    total, percentage, grade = get_result(marks)

    print(name, ":", "Total =", total,
          "| Percentage =", percentage,
          "| Grade =", grade)


# Output:
# Riya : Total = 341 | Percentage = 85.25 | Grade = A
# Aarav : Total = 329 | Percentage = 82.25 | Grade = A
# Meera : Total = 372 | Percentage = 93.0 | Grade = A
# Karan : Total = 310 | Percentage = 77.5 | Grade = A
# Priya : Total = 354 | Percentage = 88.5 | Grade = A
