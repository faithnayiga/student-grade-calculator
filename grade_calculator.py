# ==========================================
# Student Grade Calculator
# Created by: Faith Bukenya
# ==========================================


def calculate_grade(average):
    if average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 50:
        return "D"
    else:
        return "F"


def calculate_status(average):
    if average >= 50:
        return "PASS"
    else:
        return "FAIL"


print("=" * 45)
print("      STUDENT GRADE CALCULATOR")
print("=" * 45)


student_name = input("Enter student name: ")


subjects = [
    "Mathematics",
    "English",
    "Science",
    "History",
    "ICT"
]


marks = []


for subject in subjects:
    while True:
        try:
            mark = float(input(f"Enter marks for {subject}: "))

            if 0 <= mark <= 100:
                marks.append(mark)
                break
            else:
                print("Please enter marks between 0 and 100.")

        except ValueError:
            print("Invalid input. Please enter numbers only.")


total = sum(marks)

average = total / len(marks)


grade = calculate_grade(average)

status = calculate_status(average)


print("\n" + "=" * 45)

print(f"Student : {student_name}")

print(f"Total   : {total:.2f}")

print(f"Average : {average:.2f}")

print(f"Grade   : {grade}")

print(f"Status  : {status}")

print("=" * 45)