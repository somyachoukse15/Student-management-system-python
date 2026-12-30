"""Student Management System with CSV-based persistent storage."""
import csv
from pathlib import Path

DATA_FILE = Path(__file__).with_name("students.csv")
FIELDS = ["name", "roll", "branch"]


def load_students():
    """Return all saved student records."""
    if not DATA_FILE.exists():
        return []
    with DATA_FILE.open("r", newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def save_students(students):
    """Save student records to the CSV file."""
    with DATA_FILE.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(students)


def add_student():
    students = load_students()
    name = input("Enter student name: ").strip()
    roll = input("Enter roll number: ").strip()
    branch = input("Enter branch: ").strip()

    if not name or not roll or not branch:
        print("All fields are required.")
        return
    if any(student["roll"].casefold() == roll.casefold() for student in students):
        print("A student with this roll number already exists.")
        return

    students.append({"name": name, "roll": roll, "branch": branch})
    save_students(students)
    print("Student added successfully.")


def view_students():
    students = load_students()
    if not students:
        print("No student records found.")
        return

    print("\nSTUDENT RECORDS")
    print("-" * 55)
    for student in students:
        print(
            f"Name: {student['name']} | Roll: {student['roll']} "
            f"| Branch: {student['branch']}"
        )


def search_student():
    roll = input("Enter roll number to search: ").strip().casefold()
    for student in load_students():
        if student["roll"].casefold() == roll:
            print(
                f"Found: {student['name']} | Roll: {student['roll']} "
                f"| Branch: {student['branch']}"
            )
            return
    print("Student not found.")


def update_student():
    students = load_students()
    roll = input("Enter roll number of the student to update: ").strip().casefold()

    for student in students:
        if student["roll"].casefold() == roll:
            name = input(f"New name [{student['name']}]: ").strip()
            branch = input(f"New branch [{student['branch']}]: ").strip()
            student["name"] = name or student["name"]
            student["branch"] = branch or student["branch"]
            save_students(students)
            print("Student updated successfully.")
            return
    print("Student not found.")


def delete_student():
    students = load_students()
    roll = input("Enter roll number of the student to delete: ").strip().casefold()
    remaining = [s for s in students if s["roll"].casefold() != roll]

    if len(remaining) == len(students):
        print("Student not found.")
        return

    save_students(remaining)
    print("Student deleted successfully.")


def main():
    actions = {
        "1": view_students,
        "2": add_student,
        "3": search_student,
        "4": update_student,
        "5": delete_student,
    }

    while True:
        print("\n" + "=" * 12 + " STUDENT MANAGEMENT SYSTEM " + "=" * 12)
        print("1. View students")
        print("2. Add student")
        print("3. Search student")
        print("4. Update student")
        print("5. Delete student")
        print("6. Exit")

        choice = input("Choose an option (1-6): ").strip()
        if choice == "6":
            print("Goodbye!")
            break

        action = actions.get(choice)
        if action:
            action()
        else:
            print("Invalid choice. Please select a number from 1 to 6.")


if __name__ == "__main__":
    main()
