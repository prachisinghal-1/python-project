def calculate_grade(percentage):
    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"
    else:
        return "F"

students = []

while True:
    print("\n----- Student Grade Management System -----")
    print("1. Add Student")
    print("2. View Records")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter student name: ")

        m1 = float(input("Enter marks of Subject 1: "))
        m2 = float(input("Enter marks of Subject 2: "))
        m3 = float(input("Enter marks of Subject 3: "))

        total = m1 + m2 + m3
        percentage = ( total )/ 3
        grade = calculate_grade(percentage)

        students.append([name, total, percentage, grade])

        print("Record Added Successfully!")

    elif choice == "2":
        if len(students) == 0:
            print("No records found.")
        else:
            print("\nName\tTotal\tPercentage\tGrade")
            print("-" * 40)

            for student in students:
                print(student[0], "\t", student[1], "\t", round(student[2], 2), "%\t\t", student[3])

    elif choice == "3":
        print("Program Ended.")
        break

    else:
        print("Invalid Choice!")