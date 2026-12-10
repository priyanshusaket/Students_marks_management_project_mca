"""
Student Marks Management and Analysis
MCA Mini Project | Introduction to AI & Data Science using Python

Features:
- Stores student records using Python dictionaries and lists.
- Adds, views, searches, and analyzes student marks.
- Uses file handling to read/write CSV data.
- Uses exception handling for invalid input and file errors.
- Uses NumPy for totals, averages, highest/lowest marks, and class statistics.
"""

import csv
import os
import numpy as np

DATA_FILE = "students.csv"
SUBJECTS = ["Python", "Mathematics", "AI_DS"]
PASS_MARK = 40


def load_students(filename=DATA_FILE):
    """Load student records from CSV into a list of dictionaries."""
    students = []
    try:
        with open(filename, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                students.append({
                    "Roll_No": int(row["Roll_No"]),
                    "Name": row["Name"],
                    "Python": float(row["Python"]),
                    "Mathematics": float(row["Mathematics"]),
                    "AI_DS": float(row["AI_DS"]),
                })
    except FileNotFoundError:
        print(f"Data file '{filename}' was not found. A new file will be created when you save.")
    except (ValueError, KeyError) as error:
        print(f"Data format error: {error}")
    except OSError as error:
        print(f"Unable to read file: {error}")
    return students


def save_students(students, filename=DATA_FILE):
    """Save all student records to a CSV file."""
    fieldnames = ["Roll_No", "Name"] + SUBJECTS
    try:
        with open(filename, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(students)
        print(f"Records saved successfully to '{filename}'.")
    except OSError as error:
        print(f"Unable to save records: {error}")


def get_valid_mark(subject):
    """Read and validate a mark from 0 to 100."""
    while True:
        try:
            mark = float(input(f"Enter marks in {subject} (0-100): "))
            if 0 <= mark <= 100:
                return mark
            print("Marks must be between 0 and 100.")
        except ValueError:
            print("Invalid input. Please enter a number.")


def add_student(students):
    """Add a new student after validating roll number and marks."""
    try:
        roll_no = int(input("Enter roll number: "))
        if any(student["Roll_No"] == roll_no for student in students):
            print("This roll number already exists.")
            return
        name = input("Enter student name: ").strip()
        if not name:
            print("Name cannot be empty.")
            return

        record = {"Roll_No": roll_no, "Name": name}
        for subject in SUBJECTS:
            record[subject] = get_valid_mark(subject)
        students.append(record)
        save_students(students)
        print("Student added successfully.")
    except ValueError:
        print("Invalid roll number. Please enter an integer.")


def display_students(students):
    """Display all student records with calculated totals and percentages."""
    if not students:
        print("No student records available.")
        return

    print("\n" + "-" * 92)
    print(f"{'Roll':<7}{'Name':<20}{'Python':>10}{'Maths':>10}{'AI & DS':>10}{'Total':>10}{'Percent':>12}")
    print("-" * 92)
    for student in students:
        marks = np.array([student[s] for s in SUBJECTS], dtype=float)
        total = np.sum(marks)
        percentage = np.mean(marks)
        print(f"{student['Roll_No']:<7}{student['Name']:<20}{marks[0]:>10.1f}{marks[1]:>10.1f}"
              f"{marks[2]:>10.1f}{total:>10.1f}{percentage:>11.2f}%")
    print("-" * 92)


def search_student(students):
    """Search a student by roll number."""
    try:
        roll_no = int(input("Enter roll number to search: "))
        for student in students:
            if student["Roll_No"] == roll_no:
                print("\nStudent Found:")
                print(student)
                marks = np.array([student[s] for s in SUBJECTS], dtype=float)
                print(f"Total: {np.sum(marks):.1f}/300 | Percentage: {np.mean(marks):.2f}%")
                return
        print("Student not found.")
    except ValueError:
        print("Invalid roll number.")


def analyze_students(students):
    """Perform class-level analysis using NumPy."""
    if not students:
        print("No records available for analysis.")
        return

    matrix = np.array([[student[s] for s in SUBJECTS] for student in students], dtype=float)
    totals = np.sum(matrix, axis=1)
    percentages = np.mean(matrix, axis=1)
    subject_averages = np.mean(matrix, axis=0)

    topper_index = int(np.argmax(percentages))
    lowest_index = int(np.argmin(percentages))
    passed = np.all(matrix >= PASS_MARK, axis=1)

    print("\n========== CLASS ANALYSIS ==========")
    print(f"Number of students       : {len(students)}")
    print(f"Class average percentage : {np.mean(percentages):.2f}%")
    print(f"Highest percentage       : {np.max(percentages):.2f}%")
    print(f"Lowest percentage        : {np.min(percentages):.2f}%")
    print(f"Students passed all      : {np.count_nonzero(passed)}")
    print(f"Students needing support : {len(students) - np.count_nonzero(passed)}")
    print(f"Topper                   : {students[topper_index]['Name']}")
    print(f"Lowest performer         : {students[lowest_index]['Name']}")
    print("\nSubject-wise averages:")
    for subject, average in zip(SUBJECTS, subject_averages):
        print(f"{subject:<15}: {average:.2f}")
    print("====================================")


def main():
    students = load_students()

    while True:
        print("\n===== STUDENT MARKS MANAGEMENT SYSTEM =====")
        print("1. Display all students")
        print("2. Add a student")
        print("3. Search student by roll number")
        print("4. Analyze class performance")
        print("5. Save records")
        print("0. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            display_students(students)
        elif choice == "2":
            add_student(students)
        elif choice == "3":
            search_student(students)
        elif choice == "4":
            analyze_students(students)
        elif choice == "5":
            save_students(students)
        elif choice == "0":
            save_students(students)
            print("Thank you for using the Student Marks Management System.")
            break
        else:
            print("Invalid choice. Please select from the menu.")


if __name__ == "__main__":
    main()
