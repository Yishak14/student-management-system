students = []
def display_menu():
    print("\n1. Register Student")
    print("2. View All Students")
    print("3. Search Student")
    print("4. Exit")
def register_student():
    name = input("What is your name? ").strip()
    student_id = input("What is your ID? ").strip()
    is_duplicate = any(s["student_id"] == student_id for s in students)

    if is_duplicate:
        print("This ID is already taken. Try again.")
    else:
        department = input("Which department are you in? ").strip()
        students.append({
            "name": name,
            "student_id": student_id,
            "department": department,
        })
        print("Student registered successfully!")
def view_students():
    print("Recorded Students:")
    if not students:
        print("No students recorded yet.")
    for student in students:
        print(
            f"Name: {student['name']}, "
            f"ID: {student['student_id']}, "
            f"Department: {student['department']}"
        )
def search_student():
    search_id = input("Enter student ID: ").strip()
    print("Search Results:")
    for student in students:
        if student["student_id"] == search_id:
            print("Student found!")
            print(f"Name: {student['name']}")
            print(f"Department: {student['department']}")
            break
    else:
        print("Student not found.")
def main():
    while True:
        display_menu()

        choice = input("Choose an option: ").strip()

        if choice == "1":
            register_student()

        elif choice == "2":
            view_students()

        elif choice == "3":
            search_student()

        elif choice == "4":
            print("Goodbye!")
            break

        else:
            print("Invalid option. Please choose 1–4.")
main()