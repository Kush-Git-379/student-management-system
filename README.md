# Student Information System

A feature-complete **CLI-based student records management system** built in Python. Stores student data in CSV files and supports full CRUD operations — add, view, search, update, and delete — with input validation, colour-coded terminal output, and formatted table display.

---

## Features

- **Add** new student records with field-level validation (name, class, roll number, DOB, gender, phone)
- **View** all records in a formatted PrettyTable
- **Search** by roll number
- **Update** any student record by roll number
- **Delete** a student record by roll number
- Colour-coded terminal UI using `termcolor`
- Automatic duplicate header removal when appending to CSV

---

## Project Structure

```
student-management-system/
│
├── student_management.py   # Main application
├── students.csv            # Auto-generated student database (created on first add)
├── raw_data.csv            # Intermediate file used during write operations
└── README.md
```

---

## Setup

### Prerequisites
```bash
pip install termcolor prettytable
```

### Run
```bash
python student_management.py
```

---

## Menu Options

```
 > [1]  Add New Student
 > [2]  View Students
 > [3]  Search Student
 > [4]  Update Student
 > [5]  Delete Student
 > [6]  Project Development Team
 > [7]  Quit
```

---

## Data Storage

Records are stored in `students.csv` with the following fields:

| Field | Validation |
|---|---|
| Student Name | Letters only, no digits |
| Father's Name | Letters only, no digits |
| Class | Must be 1–12 |
| Roll No | Must be numeric |
| DOB | Format: DD/MM/YYYY |
| Sex | M / F / T |
| Phone | Exactly 10 digits |

---

## Sample Output

```
 //====\    ========    //====\ STUDENT
||             ||      ||       INFORMATION
 \====\        ||       \====\  SYSTEM
      ||       ||            ||
 \====//    ========    \====//

        +--------------------------------------+
        | Welcome To Student Information System ! |
        +--------------------------------------+

 > CHOOSE AN OPTION :

 > [1]  Add New Student
 > [2]  View Students
 ...
```

After adding a student:
```
 [+] Quick Overview :
+----------+----------+-------+---------+------------+------------+------------+
| Student  |  Father  | Class | Roll No |    DOB     | Sex(M/F/T) |   Phone    |
+----------+----------+-------+---------+------------+------------+------------+
| Kush M.  | Mehta Sr |  12   |   101   | 01/01/2005 |     M      | 9876543210 |
+----------+----------+-------+---------+------------+------------+------------+
 [+] Data Saved Successfully !
```

---

## Author

**Kush Mehta** — 23BEC096  
B.Tech Electronics and Communication Engineering  
Institute of Technology, Nirma University
