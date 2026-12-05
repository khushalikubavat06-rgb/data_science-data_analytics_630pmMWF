import json
import os

# create a file 
file="Students.json"

# load data 
def load_data():
    if os.path.exists(file):
        with open(file, "r") as f:
            return json.load(f)
    return []

# save data
def save_data(data):
    with open(file, "w") as f:
        json.dump(data, f, indent=4)


# create a function for adding a student
def add_student():
    students=load_data()
    sid=input("Enter Student ID: ")
    if any(s['id']==sid for s in students):
        print("Student ID already exists. Please try again.")
        return
    name=input("Enter Student Name: ")
    age=input("Enter Student Age: ")
    grade=input("Enter Student Grade: ")
    gender=input("Enter Student Gender: ")
    course=input("Enter Student Course: ")
    # add students in student.json file
    students.append({
        "id": sid,
        "name": name,
        "age": age,
        "grade": grade,
        "gender": gender,
        "course": course
    })
    # save data in student.json file
    save_data(students)
    print("Student added successfully.")

# create a function for viewing students
def view_students():
    students = load_data()
    if not students:
        print("No students found.")
        return
    for s in students:
        print(s)

# create a function for searching a student
def search_student():
    students = load_data()
    sid = input("Enter Student ID to search: ")
    for s in students:
        if s["id"]==sid:
            print(s)
            return
    print("Student not found.")

# create a function for updating a student
def update_student():
    students = load_data()
    sid = input("Enter Student ID to update: ")
    student = next((s for s in students if s.get("id") == sid), None)
    if not student:
        print("Student not found.")
        return

    print("Press Enter to keep the current value.")
    for field in ("name", "age", "grade", "gender", "course"):
        value = input(f"Enter {field.title()} [{student.get(field, '')}]: ").strip()
        if value:
            student[field] = value
    save_data(students)
    print("Student updated successfully.")

# create a function for deleting a student
def delete_student():
    students = load_data()
    sid = input("Enter Student ID to delete: ")
    student = next((s for s in students if s.get("id") == sid), None)
    if not student:
        print("Student not found.")
        return

    students.remove(student)
    save_data(students)
    print("Student deleted successfully.")


# case base app
while True:
    print("===========================================")
    print("========Student Management System==========")
    print("===========================================")

    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice =input("Enter your choice (1-6): ")
    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        update_student()
    elif choice == "5":
        delete_student()
    elif choice == "6":
        print("Thanks for using the Student Management System. Goodbye!")
        break
    else:
        print("Invalid choice. Please try again.")