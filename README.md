# Student Marks Management and Analysis

**Course:** MCA  
**Subject:** Introduction to Artificial Intelligence & Data Science using Python  
**Project Topic:** Student Marks Management and Analysis

## 1. Aim
To develop a menu-driven Python application that stores student marks, manages student records, and analyzes academic performance using Python data structures, CSV file handling, exception handling, and NumPy.

## 2. Objectives
- Store student details and marks in a structured format.
- Add, display, and search student records.
- Calculate total marks and percentage.
- Identify the class topper and lowest performer.
- Calculate subject-wise and overall averages.
- Handle invalid inputs and file-related errors.

## 3. Tools and Technologies
- Python 3
- NumPy
- CSV module
- Any Python IDE (IDLE, VS Code, PyCharm) or terminal

## 4. Dataset Source
The file `students.csv` is a small **synthetic sample dataset created for this academic project**. It contains 10 fictional student records and marks in Python, Mathematics, and AI & Data Science. It is not collected from a real institution.

## 5. Project Files
```text
Student_Marks_Management_Project/
├── main.py
├── students.csv
├── README.md
├── ASSIGNMENT.md
├── PRESENTATION_NOTES.md
└── output/
    ├── sample_run.txt
    ├── student_performance.png
    └── subject_average.png
```

## 6. How to Run
1. Install Python 3.
2. Open a terminal in this project folder.
3. Install NumPy:
   ```bash
   python -m pip install numpy
   ```
4. Run the program:
   ```bash
   python main.py
   ```
5. Choose an option from the menu. Use option `0` to save records and exit.

> Keep `main.py` and `students.csv` in the same folder. If the CSV file is missing, the program displays a message; add records through the menu to create it.

## 7. Main Features
1. Display all student records.
2. Add a new student with marks validation (0–100).
3. Search by roll number.
4. Analyze class performance with NumPy.
5. Save records to CSV.

## 8. Concepts Used
- **List:** stores multiple student records.
- **Dictionary:** stores each student's roll number, name, and subject marks.
- **Functions:** divide the program into reusable tasks.
- **File handling:** reads and writes CSV records.
- **Exception handling:** manages invalid numeric input, missing files, and file errors.
- **NumPy arrays:** calculate totals, averages, maximum, minimum, and pass counts.

## 9. Expected Result
The application displays student marks, totals, percentages, subject-wise averages, class average, highest and lowest percentages, and the number of students who passed all subjects.

## 10. Team Details
- Student 1: [Enter Name and Roll Number]
- Student 2 (if applicable): [Enter Name and Roll Number]
- Class: MCA

## 11. GitHub Repository
After creating your repository, paste its URL here: [Paste GitHub Repository Link]
