from random import choice

from data.file_manager import (read_from_csv, save_to_csv)


def get_validated_marks(subject):
    """Get and validate marks for a subject"""
    while True:  # Keep asking until valid input
        try:
            marks_input = input(f"Enter {subject} Marks: ").strip()

            # Check for empty input
            if not marks_input:
                print("Marks cannot be empty. Please enter a value.")
                continue

            marks = int(marks_input)  # Try to convert to integer

            # Check range
            if marks < 0 or marks > 100:
                print("Marks must be between 0 and 100. Please try again.")
                continue

            return marks  # Valid input - exit the loop

        except ValueError:
            print("Invalid input. Please enter a number (e.g., 85).")

def assign_grades(average):
    try:
        if average >= 90:
            grade = "A"
            return grade
        elif average >= 80:
            grade = "B"
            return grade
        elif average >= 70:
            grade = "C"
            return grade
        elif average >= 60:
            grade = "D"
            return grade
        else:
            grade = "F"
            return grade
    except Exception as e:
        print(f"Error assigning grade: {e}")
        return None

def display_student_info(student_id):
    try:
        students = read_from_csv()
        for student in students:
            if student['id'] == student_id:
                print(f"""
                    Student Details:
                    ───────────────
                    • ID:     {student['id']}
                    • Name:   {student['name']}
                    • Class:  {student['class']}
                    """)
    except Exception as e:
        print(f"Invalid input. {e}")

def display_student_marks(student_id):
    try:
        students = read_from_csv()
        for student in students:
            if student['id'] == student_id:
                print(f"""
                    Student Details:
                    ───────────────
                    • English:     {student['english']}
                    • Urdu:   {student['urdu']}
                    • Math:  {student['maths']}
                    • Science: {student['science']}
                    • Average:  {student['average']}
                    • Grade:  {student['grade']}
                    """)
    except Exception as e:
        print(f"Invalid input. {e}")


def update_info(student):
    """Update student information only"""
    print("Current information:")
    print(f"Name: {student['name']}")
    print(f"Class: {student['class']}")
    print("\nEnter new information (press Enter to keep current value):")

    new_name = input(f"Enter new Name [{student['name']}]: ").strip()
    if new_name:
        student['name'] = new_name  # Name stays as string

    new_class = input(f"Enter new Class [{student['class']}]: ").strip()
    if new_class:
        student['class'] = new_class  # Class stays as string

    print("Information updated!")


def update_marks(student):
    """Update student marks with proper type conversion"""
    print("Current marks:")
    print(f"English: {student['english']}")
    print(f"Maths: {student['maths']}")
    print(f"Urdu: {student['urdu']}")
    print(f"Science: {student['science']}")
    print(f"Average: {student['average']}")
    print(f"Grade: {student['grade']}")

    print("\nEnter new marks (press Enter to keep current value):")

    def get_updated_mark(subject, current_mark):
        while True:
            try:
                mark_input = input(f"Enter new {subject} marks [{current_mark}]: ").strip()
                if not mark_input:  # Keep current value
                    return current_mark

                mark = int(mark_input)  # Convert to int for validation
                if 0 <= mark <= 100:
                    return str(mark)  # Convert back to string for storage
                else:
                    print("Marks must be between 0 and 100.")
            except ValueError:
                print("Please enter a valid number.")

    # Update marks (store as strings)
    student['english'] = get_updated_mark("English", student['english'])
    student['maths'] = get_updated_mark("Maths", student['maths'])
    student['urdu'] = get_updated_mark("Urdu", student['urdu'])
    student['science'] = get_updated_mark("Science", student['science'])

    # Calculate average - convert to numbers for calculation
    english_int = int(student['english'])
    maths_int = int(student['maths'])
    urdu_int = int(student['urdu'])
    science_int = int(student['science'])

    average = (english_int + maths_int + urdu_int + science_int) / 4

    # Store average as string (to match CSV format)
    student['average'] = str(average)
    student['grade'] = assign_grades(average)  # This should return a string

    print("Marks updated and grades recalculated!")

def get_student():

    print(" -- Search Student -- ")
    try:
        student_id = input("Enter Student ID: ")
        display_student_info(student_id)
        try:
            while True:
                choice = input("Enter yes to display marks or no to exit:").strip().lower()
                if choice == "yes":
                    display_student_marks(student_id)
                elif choice == "no":
                    break
                else:
                    print("Invalid choice. Please enter yes or no.")
        except Exception as e:
            print(f"Error: {e}")

    except ValueError:
        print("Invalid input. Please enter a valid integer.")

def accending_order():
    """Sort students by average in ascending order"""
    students = read_from_csv()

    if not students:
        print("No students found.")
        return
    try:
        # Sort students by average (ascending order) - REMOVE reverse=True
        sorted_students = sorted(students, key=lambda s: float(s['average']))  # No reverse=True

        print("Students in this class (Lowest to Highest):")
        for student in sorted_students:
            print(
                f"Name: {student['name']}, ID: {student['id']}, Average: {student['average']}, Grade: {student['grade']}")

    except Exception as e:
        print(f"Error: {e}")

def descending_order():
    """Sort students by average in descending order"""
    students = read_from_csv()

    if not students:
        print("No students found.")
        return
    try:
        # Sort students by average (ascending order) - REMOVE reverse=True
        sorted_students = sorted(students, key=lambda s: float(s['average']), reverse=True)

        print("Students in this class (Lowest to Highest):")
        for student in sorted_students:
            print(
                f"Name: {student['name']}, ID: {student['id']}, Average: {student['average']}, Grade: {student['grade']}")

    except Exception as e:
        print(f"Error sorting students: {e}")


def sort_students_by_grade():
    """ Sort students by grade in ascending and descending order """
    choice = int(input("Sort students by average numbers. 1. Accending order 2. Descending order:"))
    if choice == 1:
        accending_order()
    elif choice == 2:
       descending_order()
    else:
        print("Invalid choice. Please try again.")

def find_highest_grade():
    students = read_from_csv()

    if not students:
        print("No students found.")
        return

    try:
        # Use max() with key parameter to find student with highest average
        highest_marks = max(students, key=lambda s: float(s['average']))

        print(f" Highest Grade Holder:")
        print(f"Name: {highest_marks['name']}")
        print(f"Average: {highest_marks['average']}")
        print(f"Grade: {highest_marks['grade']}")

    except Exception as e:
        print(f"Error: {e}")


def find_top_students():
    students = read_from_csv()

    if not students:
        print("No students found.")
        return

    try:
        # Sort students by average (descending order)
        sorted_students = sorted(students,
                                 key=lambda s: float(s['average']),
                                 reverse=True)

        print("🏆 TOP PERFORMERS:")
        print("=" * 30)

        for i, student in enumerate(sorted_students[:3], 1):  # Top 3
            print(f"{i}. {student['name']} - Average: {student['average']} - Grade: {student['grade']}")

    except Exception as e:
        print(f"Error: {e}")


def find_lowest_grade():
    students = read_from_csv()

    if not students:
        print("No students found.")
        return
    try:
        lowest_marks = min(students, key=lambda s: float(s['average']))
        print(f"Lowest Grade Holder:")
        print(f"Name: {lowest_marks['name']}")
        print(f"Average: {lowest_marks['average']}")
        print(f"Grade: {lowest_marks['grade']}")

    except Exception as e:
        print(f"Error: {e}")

def find_students_in_class():
    """Find students in a specific class"""
    students = read_from_csv()
    class_num = input("Enter class: ").strip()
    students_in_class = [student for student in students if student['class'] == class_num]
    if not students_in_class:
        print("No students found in this class.")
    else:
        print("Students in this class:")
        for student in students_in_class:
            print(f"Name: {student['name']}, ID: {student['id']}, Average: {student['average']}, Grade: {student['grade']}")

def pass_and_fail_students():
    """ Find students who passed and failed in a specific class """
    students = read_from_csv()

    if not students:
        print("No students found.")

    class_num = input("Enter class: ").strip()

    #Check if class exists
    class_students = [student for student in students if student['class'] == class_num]
    if not class_students:
        print("No students found in this class.")


    print(f"Students in class{class_num}:")
    choice = input("1. Pass students\n 2. Fail students: ")
    if choice == "1":
        pass_students = [student for student in students if student['class'] == class_num and float(student['average']) >= 60]
        print("=" * 40)
        if pass_students:
            for student in pass_students:
                print(f"Name: {student['name']}, Average: {student['average']}, Grade: {student['grade']}")
        else:
            print("No students passed in this class.")

    elif choice == "2":
        fail_students = [student for student in students if student['class'] == class_num and float(student['average']) < 60]
        print("=" * 40)
        if fail_students:
            for student in fail_students:
                print(f"Name: {student['name']}, Average: {student['average']}, Grade: {student['grade']}")
        else:
            print("No students failed in this class.")
    else:
        print("Invalid choice. Please try again.")

def find_average_marks_of_students():
    students = read_from_csv()

    class_average = sum(float(s['average']) for s in students) / len(students)
    print(f"Average marks of students in class: {class_average}")



