
import sqlite3

# Connect Database
conn = sqlite3.connect("students.db")
cursor = conn.cursor()

# Create Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    age INTEGER NOT NULL,
    marks REAL NOT NULL
)
""")

conn.commit()


# Add Student
def add_student():
    print("\n--- Add Student ---")

    name = input("Enter student name: ").strip()

    if not name:
        print("Name cannot be empty!")
        return

    try:
        age = int(input("Enter student age: "))
        marks = float(input("Enter student marks: "))

        if age <= 0 or marks < 0 or marks > 100:
            print("Please enter valid age and marks!")
            return

        cursor.execute(
            "INSERT INTO students (name, age, marks) VALUES (?, ?, ?)",
            (name, age, marks)
        )

        conn.commit()
        print("Student added successfully!")

    except ValueError:
        print("Please enter valid numbers!")


# View Students
def view_students():
    print("\n--- All Students ---")

    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()

    if not students:
        print("No student records found!")
        return

    for student in students:
        print(student)


# Search Student
def search_student():
    print("\n--- Search Student ---")

    name = input("Enter student name: ").strip()

    cursor.execute(
        "SELECT * FROM students WHERE name LIKE ?",
        ('%' + name + '%',)
    )

    students = cursor.fetchall()

    if students:
        for student in students:
            print(student)
    else:
        print("Student not found!")


# Update Student
def update_student():
    print("\n--- Update Student ---")

    try:
        student_id = int(input("Enter student ID: "))

        cursor.execute(
            "SELECT * FROM students WHERE id = ?",
            (student_id,)
        )

        student = cursor.fetchone()

        if student is None:
            print("Student not found!")
            return

        name = input("Enter new name: ").strip()
        age = int(input("Enter new age: "))
        marks = float(input("Enter new marks: "))

        if not name or age <= 0 or marks < 0 or marks > 100:
            print("Invalid details!")
            return

        cursor.execute("""
        UPDATE students
        SET name = ?, age = ?, marks = ?
        WHERE id = ?
        """, (name, age, marks, student_id))

        conn.commit()
        print("Student updated successfully!")

    except ValueError:
        print("Please enter valid details!")


# Delete Student
def delete_student():
    print("\n--- Delete Student ---")

    try:
        student_id = int(input("Enter student ID: "))

        cursor.execute(
            "SELECT * FROM students WHERE id = ?",
            (student_id,)
        )

        student = cursor.fetchone()

        if student is None:
            print("Student not found!")
            return

        confirm = input("Are you sure? (yes/no): ").lower()

        if confirm == "yes":
            cursor.execute(
                "DELETE FROM students WHERE id = ?",
                (student_id,)
            )

            conn.commit()
            print("Student deleted successfully!")
        else:
            print("Delete cancelled.")

    except ValueError:
        print("Please enter a valid ID!")


# Main Menu
while True:

    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        update_student()

    elif choice == "5":
        delete_student()

    elif choice == "6":
        print("Thank you for using Student Management System!")
        break

    else:
        print("Invalid choice! Please try again.")


# Close Database
conn.close()
