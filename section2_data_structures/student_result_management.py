students = {
    "Amit": 85,
    "Riya": 92,
    "John": 76,
    "Sara": 88,
    "Karan": 65
}

average = sum(students.values()) / len(students)

topper = max(students, key=students.get)

grades = {name: ("A" if marks >= 90 else "B" if marks >= 75 else "C" if marks >= 60 else "F")
          for name, marks in students.items()}

print("Average marks:", average)
print("Topper:", topper, "with", students[topper], "marks")
print("Grades:")
for name, grade in grades.items():
    print(name, "-", grade)