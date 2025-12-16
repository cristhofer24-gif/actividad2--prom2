# main.py

from python.student_registry import Student, StudentRegistry

def show_menu():
    print("\nStudent Registry")
    print("1. Add student")
    print("2. Remove student")
    print("3. Find student")
    print("4. List students")
    print("5. Exit")


def main():
    registry = StudentRegistry()

    while True:
        show_menu()
        option = input("Select an option (1-5): ")

        if option == "1":
            student_id = input("Enter student ID: ")
            name = input("Enter student name: ")
            age = input("Enter student age: ")

            student = Student(student_id, name, age)
            registry.add_student(student)

        elif option == "2":
            student_id = input("Enter student ID to remove: ")
            registry.remove_student(student_id)

        elif option == "3":
            student_id = input("Enter student ID to find: ")
            registry.find_student(student_id)

        elif option == "4":
            registry.list_students()

        elif option == "5":
            print("👋 Exiting program. See you!")
            break

        else:
            print("⚠️ Invalid option. Please select a number between 1 and 5.")


if __name__ == "__main__":
    main()

# Proyecto Actividad 2 - Programación II
Add student registry activity
