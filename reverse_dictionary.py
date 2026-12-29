grades = {
    "John": "A",
    "Sara": "B",
    "Musa": "A"
}

reversed_grades = {}

for student, grade in grades.items():

    if grade in reversed_grades:
        reversed_grades[grade].append(student)

    else:
        reversed_grades[grade] = [student]

print(reversed_grades)
