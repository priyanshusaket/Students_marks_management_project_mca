# MCA ASSIGNMENT
## Student Marks Management and Analysis Using Python

**Subject:** Introduction to Artificial Intelligence & Data Science using Python  
**Class:** MCA  
**Topic:** Student Marks Management and Analysis

### 1. Introduction
Student Marks Management and Analysis is a Python-based mini project designed to maintain student academic records and analyze their performance. The system stores roll numbers, names, and subject marks. It can display records, add new students, search for a student, and generate class-level statistics.

### 2. Aim
To design and implement a menu-driven Student Marks Management System using Python data structures, file handling, exception handling, and NumPy.

### 3. Objectives
1. To store student information in an organized way.
2. To perform add, display, and search operations.
3. To calculate total marks and percentage.
4. To calculate subject-wise and class averages.
5. To identify the highest and lowest performers.
6. To maintain records in a CSV file.
7. To handle invalid input and file errors safely.

### 4. Software and Libraries Required
- Python 3.x
- NumPy library
- CSV module (built into Python)
- VS Code / IDLE / PyCharm

### 5. Dataset Description
The project uses `students.csv`, a synthetic sample dataset created for demonstration. It contains 10 fictional students. Each record has:
- Roll number
- Student name
- Python marks
- Mathematics marks
- AI & Data Science marks

Each subject is marked out of 100. A student is considered to have passed all subjects when the student obtains at least 40 marks in every subject.

### 6. Concepts Used

#### 6.1 Python Data Structures
A list stores all student records. Each student is represented by a dictionary containing the roll number, name, and marks in three subjects. This makes the records easy to access and update.

#### 6.2 Functions
The program uses separate functions for loading data, saving data, adding a student, displaying records, searching, and analyzing results. Functions improve readability, modularity, and reusability.

#### 6.3 File Handling
The CSV file is opened using Python's `with open()` statement. `csv.DictReader` reads rows as dictionaries, while `csv.DictWriter` writes records to the file. The `with` statement closes the file automatically after the operation.

#### 6.4 Exception Handling
The program uses `try-except` blocks to handle invalid numeric entries, missing files, malformed records, and file access errors. This prevents common input and file errors from terminating the program unexpectedly.

#### 6.5 NumPy
NumPy converts marks into arrays and performs numerical calculations:
- `np.sum()` calculates total marks.
- `np.mean()` calculates averages and percentages.
- `np.max()` and `np.min()` find the highest and lowest values.
- `np.argmax()` and `np.argmin()` identify the corresponding student.
- `np.count_nonzero()` counts students who passed all subjects.

### 7. Algorithm
1. Start the program.
2. Read student records from `students.csv`.
3. Display the menu.
4. Accept the user's choice.
5. If the choice is Display, show all student records.
6. If the choice is Add, validate the roll number, name, and marks, then save the record.
7. If the choice is Search, find the student using the roll number.
8. If the choice is Analyze, use NumPy to calculate class statistics.
9. If the choice is Save, write all records to the CSV file.
10. If the choice is Exit, save records and terminate the program.

### 8. Program Code
The complete executable source code is provided in the accompanying file `main.py`. Run it using `python main.py`.

### 9. Sample Output
For the included sample dataset, the analysis produces:
- Number of students: 10
- Class average percentage: 78.13%
- Highest percentage: 94.00%
- Lowest percentage: 52.00%
- Students passed all subjects: 9
- Topper: Sara Khan
- Lowest performer: Arjun Das

Subject-wise averages:
- Python: 76.50
- Mathematics: 77.60
- AI & Data Science: 80.30

Refer to the `output` folder for sample console output and charts.

### 10. Applications
- Maintaining student marks in schools and colleges.
- Generating class performance summaries.
- Identifying subjects where students may need academic support.
- Reducing repetitive manual calculations.

### 11. Advantages
- Simple and user-friendly menu.
- Organized data storage.
- Fast calculations using NumPy.
- Records can be saved and reused.
- Input and file errors are handled.

### 12. Limitations
- This is a basic single-user console application.
- It does not include a graphical user interface or login system.
- The sample dataset is synthetic and small.
- Only three subjects are configured in the current version.

### 13. Future Scope
- Add, edit, and delete student records.
- Support a variable number of subjects.
- Add a graphical user interface.
- Store records in a database such as SQLite or MySQL.
- Generate printable student report cards.

### 14. Conclusion
The project demonstrates how Python can be used to manage and analyze student marks. It combines lists, dictionaries, functions, CSV file handling, exception handling, and NumPy. The system reduces manual calculations and provides a simple summary of student and class performance.

### 15. References
1. Python Documentation: https://docs.python.org/3/
2. NumPy Documentation: https://numpy.org/doc/
3. Python CSV Module: https://docs.python.org/3/library/csv.html
