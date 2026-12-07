
students = {
    "Riya": (85, 90, 78, 88),
    "Aarav": (76, 82, 91, 80),
    "Meera": (95, 89, 92, 96),
    "Karan": (70, 75, 80, 85),
    "Priya": (88, 92, 84, 90)
}

student_name = "Riya"
marks = students[student_name]


grace_marks = list(map(lambda mark: min(mark + 5, 100), marks))


failed_marks = list(filter(lambda mark: mark < 40, marks))


print("Student:", student_name)
print("Original Marks:", marks)
print("Marks After Grace:", grace_marks)
print("Original Marks Below 40:", failed_marks)