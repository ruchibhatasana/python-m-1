
from functools import reduce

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


student_name = "Riya"
marks = students[student_name]

grace_marks = list(map(lambda mark: min(mark + 5, 100), marks))
failed_marks = list(filter(lambda mark: mark < 40, marks))

print("\nStudent:", student_name)
print("Original Marks:", marks)
print("Marks After Grace:", grace_marks)
print("Original Marks Below 40:", failed_marks)


totals = []

for marks in students.values():
    totals.append(get_total(marks))

highest_total = reduce(lambda a, b: max(a, b), totals)

for name, marks in students.items():
    if get_total(marks) == highest_total:
        print("\nTopper:", name)
        print("Highest Total:", highest_total)


# Output:
# Riya : Total = 341 | Percentage = 85.25 | Grade = A
# Aarav : Total = 329 | Percentage = 82.25 | Grade = A
# Meera : Total = 372 | Percentage = 93.0 | Grade = A
# Karan : Total = 310 | Percentage = 77.5 | Grade = A
# Priya : Total = 354 | Percentage = 88.5 | Grade = A
#
# Student: Riya
# Original Marks: (85, 90, 78, 88)
# Marks After Grace: [90, 95, 83, 93]
# Original Marks Below 40: []
#
# Topper: Meera
# Highest Total: 372
