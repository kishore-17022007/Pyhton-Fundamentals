grades = {}
n = int(input("Enter the number of students: "))
for i in range(n):
    name = input("Enter student name: ")
    mark = int(input("Enter marks for " + name + ": "))
    grades[name] = mark

for student in grades:
    mark = grades[student]

    if mark >= 90:
        grade = "A"
    elif mark >= 80:
        grade = "B"
    elif mark >= 70:
        grade = "C"
    elif mark >= 60:
        grade = "D"
    else:
        grade = "F"

    print(student, mark, grade)
