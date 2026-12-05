
print("STUDENT GRADE ANALYZER")

name = input("Enter student name: ")

subjects = ["Maths", "Physics", "Chemistry", "English", "Computer Science"]
marks = {}

for subject in subjects:
    while True:
        try:
            mark = float(input(f"Enter {subject} marks: "))
            if 0 <= mark <= 100:
                marks[subject] = mark
                break
            else:
                print("Enter marks between 0 and 100.")
        except ValueError:
            print("Enter a valid number.")

total = sum(marks.values())
average = total / len(subjects)

if average >= 90:
    grade = "A+"
elif average >= 80:
    grade = "A"
elif average >= 70:
    grade = "B"
elif average >= 60:
    grade = "C"
elif average >= 50:
    grade = "D"
elif average >= 40:
    grade = "E"
else:
    grade = "F"

status = "PASS" if all(m >= 40 for m in marks.values()) else "FAIL"

print("\n===== STUDENT REPORT =====")
print("Name:", name)

for subject, mark in marks.items():
    print(subject, ":", mark)

print("Total:", total, "/ 500")
print("Average:", average, "%")
print("Grade:", grade)
print("Result:", status)
print("==========================")
