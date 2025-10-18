from logics.student_manager import (add_student, view_students, get_student, update_student, remove_student)

def main():
    try:
        while True:
            print(" -- Welcome to the Grade Analyzer --")
            print("\n1. Add student data")
            print("2. View all students(also you can do some queries on students)")
            print("3. Update student data")
            print("4. Delete student data")
            print("5. Exit")
            choice = int(input("Enter your choice: "))

            # Input validation
            if choice == 1:
                add_student()
            elif choice == 2:
                view_students()
            elif choice == 3:
                update_student()
            elif choice == 4:
                remove_student()
            elif choice == 5:
                print("Exiting the program...")
                break
            else:
                print("Invalid choice. Please try again.")
    except Exception as e:
        print(f"An error occurred: {e}")



if __name__ == '__main__':
    main()

