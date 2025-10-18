from data.file_manager import (read_from_csv, save_to_csv)
from logics.helper import (get_validated_marks, assign_grades, display_student_info,
                           display_student_marks, update_info, update_marks, get_student,
                           sort_students_by_grade, find_highest_grade, find_lowest_grade,
                           find_students_in_class, pass_and_fail_students, find_average_marks_of_students,
                           find_top_students)


def add_student():
    students = read_from_csv()

    print("-- Add New Student --")
    name = input("Enter Student Name: ").strip()
    class_num = input("Enter Student Class Name: ").strip()

    # Get marks with PROPER validation
    print("-- Enter obtained marks of following subjects out of 100 --")
    english = get_validated_marks("English")
    maths = get_validated_marks("Maths")
    urdu = get_validated_marks("Urdu")
    science = get_validated_marks("Science")

    # Better ID generation
    #student_id = max([student['id'] for student in students], default=0) + 1
    student_id = len(students) + 1
    average = (english + maths + urdu + science) / 4
    grade = assign_grades(average)

    # Creating new dict
    new_student = {
        "id": student_id,
        "name": name,
        "class": class_num,
        "english": english,
        "maths": maths,
        "urdu": urdu,
        "science": science,
        "average": average,
        "grade": grade
    }

    # Adding to csv file
    students.append(new_student)
    save_to_csv(students)
    print(f"Student {name} added successfully.")

def view_students():
    students = read_from_csv()
    print("          -- View Students --")
    print("------------------------------------------------")
    for student in students:
        print(f"ID: {student['id']}, Name: {student['name']}, Class: {student['class']}, Average: {student['average']}, Grade: {student['grade']}")
    print("------------------------------------------------")
    print()
    choice = input("\n If you want to some queries on student. Yes to continue, No to exist: ").strip().lower()
    if choice == "yes":
        while True:
            print(" -- Some queries on students -- ")
            print("1. Find student by ID")
            print("2. Sort students by grade")
            print("3. Find highest grade")
            print("4. Find lowest grade")
            print("5. Find students in same class")
            print("6. Pass and fail students")
            print("7. Find average marks of students")
            print("8. Sort students by average")
            print("9. Find Top students")
            print("10. Exit")
            choice = input("Enter your choice: ")
            if choice == "1":
                get_student()
            elif choice == "2":
                sort_students_by_grade()
            elif choice == "3":
                find_highest_grade()
            elif choice == "4":
                find_lowest_grade()
            elif choice == "5":
                find_students_in_class()
            elif choice == "6":
                pass_and_fail_students()
            elif choice == "7":
                find_average_marks_of_students()
            elif choice == "8":
                sort_students_by_grade()
            elif choice == "9":
                find_top_students()
            elif choice == "10":
                print("Exiting the program...")
                break
            else:
                print("Invalid choice. Please try again.")
    
    else:
        print("Ending....")


def remove_student():
    students = read_from_csv()
    print("-- Remove Student --")
    try:
        student_id = int(input("Enter Student ID: "))
        #Searching and removing from csv file
        for student in students:
            if student['id'] == student_id:
                students.remove(student)
                save_to_csv(students)
                print(f"Student {student['name']} removed successfully.")
                return
        print("Student not found.")

    except ValueError:
        print("Invalid input. Please enter a valid integer.")


def update_student():
    students = read_from_csv()
    student_id = input("Enter Student ID you want to update: ")

    # Convert input to int for comparison
    try:
        search_id = int(student_id)
    except ValueError:
        print("Invalid Student ID. Please enter a number.")
        return

    student_found = False
    for student in students:
        # Convert stored ID to int for comparison
        if int(student['id']) == search_id:
            student_found = True
            display_student_info(student_id)
            display_student_marks(student_id)
            print(" --------------------- ")
            print("1. Update student info")
            print("2. Update student marks")
            print("3. Exit to main menu")

            try:
                choice = int(input("Select one option: "))
                if choice == 1:
                    update_info(student)
                elif choice == 2:
                    update_marks(student)
                elif choice == 3:
                    print("Returning to main menu.")
                    return
                else:
                    print("Invalid choice. Please choose 1, 2, or 3.")
                    continue

                # Save changes after update
                save_to_csv(students)
                print("Student updated successfully!")
                break

            except ValueError:
                print("Please enter a valid number (1, 2, or 3).")
            except Exception as e:
                print(f"Error during update: {e}")

    if not student_found:
        print(f"Student with ID {student_id} not found.")


    
