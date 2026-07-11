# Healthcare Monitoring System (Console Application)

A beginner-friendly, console-based Healthcare Monitoring System built using **Core Python** and **MySQL (MySQL Workbench)**. This project serves as a portfolio project for resumes and GitHub, demonstrating basic Python programming (variables, input/output, conditionals, loops, functions, basic exception handling) and fundamental SQL CRUD operations.

---

## Project Overview

The Healthcare Monitoring System is designed to manage patient information dynamically. Through an interactive command-line interface, hospital administrators can perform CRUD operations on patient records. All records are stored in a local MySQL database. 

This project uses standard Python library tools and a simple modular structure, making it very easy for beginners to read, modify, and explain in technical interviews.

---

## Features

1. **Add Patient**: Inserts a new patient record with input validation for fields.
2. **View All Patients**: Retrieves and displays all records from the database in a clean tabular layout.
3. **Search Patient by ID**: Searches for a patient using their unique Auto-Increment ID and displays their details in card format.
4. **Update Patient Details**: Selectively modifies patient details by ID. Pressing `Enter` keeps the current database value.
5. **Delete Patient Record**: Safely deletes a patient from the database after a confirmation prompt.
6. **Exit**: Closes the database connection cleanly and exits the program.

---

## Technologies Used

* **Language**: Core Python (Version 3.x)
* **Database**: MySQL (using MySQL Workbench)
* **Library**: `mysql-connector-python` (used to connect Python to MySQL)

---

## Folder Structure

```text
healthcare/
│
├── schema.sql           # SQL script to create the database, table, and sample data
├── requirements.txt     # Python dependency list
├── .gitignore           # File to exclude cache and IDE folders from Git tracking
├── db_connection.py     # Establishes connection to local MySQL database
├── db_operations.py     # Implements CRUD operations using basic SQL queries
├── main.py              # Main terminal user interface and input validation
└── README.md            # Detailed project documentation and guide
```

---

## Input Validation Rules

* **Patient Name**: Cannot be blank/empty.
* **Age**: Must be a positive integer greater than zero.
* **Gender**: Accepts only `Male`, `Female`, or `Other` (case-insensitive, auto-formatted to Camel Case).
* **Phone Number**: Must contain only numeric digits.
* **Disease & Doctor Name**: Cannot be blank/empty.
* **Visit Date**: Must follow `YYYY-MM-DD` format (validated using Python's standard `datetime` module).

---

## Database Setup (MySQL Workbench)

1. Open **MySQL Workbench** and connect to your local MySQL Server.
2. Open a new SQL Query tab.
3. Copy and paste the contents of [schema.sql](schema.sql) into the query editor, or open the file directly in Workbench.
4. Click the **lightning bolt icon** (Execute) to run the script.
5. This will:
   - Create a database called `healthcare_db`.
   - Create a table called `patients`.
   - Insert 5 sample patient records to get you started.
6. In MySQL Workbench, run `SELECT * FROM healthcare_db.patients;` to verify the test data is present.

---

## Installation & Setup Steps

### 1. Clone the Repository
Clone this repository to your local system:
```bash
git clone https://github.com/22-vicky/healthcare-monitoring-system.git
cd healthcare-monitoring-system
```

### 2. Install Required Python Library
Run the following command in your terminal/command prompt to install the database driver:
```bash
pip install -r requirements.txt
```

### 3. Update Database Configuration
Open [db_connection.py](db_connection.py) and modify the MySQL credentials to match your local setup:
```python
db_host = "localhost"
db_user = "root"
db_password = "your_mysql_password_here"  # Put your MySQL Workbench password here
db_name = "healthcare_db"
```

---

## How to Run

Execute the main file using Python:
```bash
python main.py
```

---

## Sample CLI Output

### Main Menu
```text
========================================
      Healthcare Monitoring System
========================================
1. Add Patient
2. View All Patients
3. Search Patient
4. Update Patient
5. Delete Patient
6. Exit
========================================
Enter your choice (1-6): 
```

### View All Patients (Tabular layout)
```text
==========================================================================================================
ID    | Patient Name         | Age   | Gender   | Phone        | Disease         | Doctor Name        | Visit Date
==========================================================================================================
1     | Rahul Sharma         | 28    | Male     | 9876543210   | Flu             | Dr. Alok Sen       | 2026-07-01
2     | Priya Patel          | 34    | Female   | 8765432109   | Migraine        | Dr. Shalini Roy    | 2026-07-03
==========================================================================================================
```

### Search Patient by ID (Card format)
```text
=========================================
             PATIENT FOUND               
=========================================
Patient ID:   3
Name:         Amit Verma
Age:          45
Gender:       Male
Phone:        7654321098
Disease:      Diabetes
Doctor Name:  Dr. Rajesh Gupta
Visit Date:   2026-07-05
=========================================
```

---

## Screenshots Section

*(You can add screenshots of your running console interface here in the README to showcase your project visually!)*

- **Main Menu Preview**: `![Main Menu](path/to/menu_screenshot.png)`
- **Add Patient & Validation Output**: `![Validation](path/to/validation_screenshot.png)`
- **View All Patients Preview**: `![View Patients](path/to/view_screenshot.png)`

---

## Future Enhancements

Some ideas to mention in interviews if asked how you could improve this system:
1. **Prescription Management**: Add another table for patient prescriptions linked by a Foreign Key (`patient_id`).
2. **Billing System**: Keep track of consulting fees and generate billing slips.
3. **Data Export**: Export patient records to a CSV file or PDF report.
4. **User Authentication**: Add a basic username/password login system for clinic receptionists.
