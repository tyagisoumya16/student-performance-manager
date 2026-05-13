import json

# FILE_NAME = "students.json"


#LOAD DATA 
def load_data():

    try:
        with open("students.json", "r") as file:
            students = json.load(file)

    except:
        students = {}

    return students


#SAVE DATA
def save_data(students):

    with open("students.json", "w") as file:
        json.dump(students, file, indent=4)


#ADD STUDENT
def add_student(students):

    name = input("Enter student name: ")

    marks = float(input("Enter marks: "))

    students[name] = marks

    save_data(students)

    print("Student added successfully")


#VIEW STUDENTS
def view_students(students):

    if not students:
        print("No students found")
        return

    print("\n--- Student Records ---")

    for name, marks in students.items():
        print(f"{name} : {marks}")


#CALCULATE AVERAGE
def calculate_average(students):

    if not students:
        print("No data available")
        return

    total = sum(students.values())

    average = total / len(students)

    print(f"\nAverage Marks: {average:.2f}")


#FIND TOPPER
def find_topper(students):

    if not students:
        print("No data available")
        return

    topper = max(students, key=students.get)

    print(f"\nTopper: {topper}")
    print(f"Marks: {students[topper]}")


#SEARCH STUDENT
def search_student(students):

    name = input("Enter student name: ")

    if name in students:
        print(f"{name} scored {students[name]} marks")

    else:
        print("Student not found")


#UPDATE MARKS
def update_marks(students):

    name = input("Enter student name: ")

    if name in students:

        new_marks = float(input("Enter new marks: "))

        students[name] = new_marks

        save_data(students)

        print("Marks updated successfully")

    else:
        print("Student not found")


#DELETE STUDENT
def delete_student(students):

    name = input("Enter student name: ")

    if name in students:

        del students[name]

        save_data(students)

        print("Student deleted successfully")

    else:
        print("Student not found")


#MAIN PROGRAM

students = load_data()

while True:

    print("\n===== STUDENT PERFORMANCE MANAGER =====")

    print("1. Add Student")
    print("2. View Students")
    print("3. Calculate Average")
    print("4. Find Topper")
    print("5. Search Student")
    print("6. Update Marks")
    print("7. Delete Student")
    print("8. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        add_student(students)

    elif choice == "2":
        view_students(students)

    elif choice == "3":
        calculate_average(students)

    elif choice == "4":
        find_topper(students)

    elif choice == "5":
        search_student(students)

    elif choice == "6":
        update_marks(students)

    elif choice == "7":
        delete_student(students)

    elif choice == "8":
        print("Exiting Program...")
        break

    else:
        print("Invalid Choice")