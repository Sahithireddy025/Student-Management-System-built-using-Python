import sqlite3
from tkinter import *

# Save Student
def save_student():

    conn = sqlite3.connect("students.db")

    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO students(name, roll, branch) VALUES(?,?,?)",
        (
            name_entry.get(),
            roll_entry.get(),
            branch_entry.get()
        )
    )

    conn.commit()
    conn.close()

    print("Student Saved")


# View Students
def view_students():

    conn = sqlite3.connect("students.db")

    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students")

    rows = cursor.fetchall()

    for row in rows:
        print(row)

    conn.close()


# Search Student
def search_student():

    conn = sqlite3.connect("students.db")

    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM students WHERE roll=?",
        (search_entry.get(),)
    )

    student = cursor.fetchone()

    conn.close()

    if student:
        print("Student Found:")
        print(student)
    else:
        print("Student Not Found")

def delete_student():

    conn = sqlite3.connect("students.db")

    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM students WHERE roll=?",
        (search_entry.get(),)
    )

    conn.commit()
    conn.close()

    print("Student Deleted")
def update_student():

    conn = sqlite3.connect("students.db")

    cursor = conn.cursor()

    cursor.execute(
        """
        UPDATE students
        SET name=?, branch=?
        WHERE roll=?
        """,
        (
            name_entry.get(),
            branch_entry.get(),
            roll_entry.get()
        )
    )

    conn.commit()
    conn.close()

    print("Student Updated")
# Main Window
root = Tk()

root.title("Student Management System")
root.geometry("600x500")


# Name
Label(root, text="Name").pack()

name_entry = Entry(root)
name_entry.pack()


# Roll Number
Label(root, text="Roll Number").pack()

roll_entry = Entry(root)
roll_entry.pack()


# Branch
Label(root, text="Branch").pack()

branch_entry = Entry(root)
branch_entry.pack()


# Search Box
Label(root, text="Search Roll Number").pack()

search_entry = Entry(root)
search_entry.pack()


# Buttons
Button(
    root,
    text="Save Student",
    command=save_student
).pack(pady=10)

Button(
    root,
    text="View Students",
    command=view_students
).pack(pady=10)

Button(
    root,
    text="Search Student",
    command=search_student
).pack(pady=10)

Button(
    root,
    text="Delete Student",
    command=delete_student
).pack(pady=10)

Button(
    root,text="Update Student",
    command=update_student
).pack(pady=10)

root.mainloop()