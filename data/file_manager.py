import csv


file_name = 'student_data.csv'

def read_from_csv():
    """Read student data from csv file"""
    try:
        with open(file_name, 'r') as file:
            reader = csv.DictReader(file)
            return [row for row in reader]
    except FileNotFoundError:
        print(f"{file_name} not found. Returning empty list.")
        return []
    except Exception as e:
        print(f"Error reading from {file_name}: {e}")
        return []

def save_to_csv(students):
    """Save student data to csv file"""
    try:
        with open(file_name, mode='w', newline='') as file:
            fieldnames = ['id', 'name', 'class', 'english', 'maths', 'urdu', 'science', 'average', 'grade']
            writer = csv.DictWriter(file, fieldnames=fieldnames)

            writer.writeheader()
            for student in students:
                writer.writerow(student)
    except Exception as e:
        print(f"Error saving to {file_name}: {e}")