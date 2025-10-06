# Project: Student Report Card System
import sqlite3

def card():
    conn = sqlite3.connect('report.db')
    cursor = conn.cursor()
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS card(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        Roll_no INTEGER,
        Name TEXT,
        Class INTEGER,
        Subject TEXT,
        Marks INTEGER,
        Grade TEXT,
        Attendance REAL,
        Remarks TEXT,
        Exam_date TEXT,
        Teacher TEXT
    )
    ''')
    conn.commit()
    conn.close()

def add():
    conn = sqlite3.connect('report.db')
    cursor = conn.cursor()
    Name = input("Name: ").strip().title()
    try:
        Roll_no = int(input("Enter Roll_No: ").strip())
        Class = int(input("Enter Class: ").strip())
        Marks = int(input("Enter Marks: ").strip())
    except ValueError:
        print("Invalid input, allow only integers.")
        return
    Subject = input("Subject: ").strip().title()
    Grade = input("Grade: ").strip().title()
    Attendance = input("Attendance: ").strip().title()
    Remarks = input("Remarks: ").strip().title()
    Exam_date = input("Exam_date: ").strip().title()
    Teacher = input("Teacher: ").strip().title()

    cursor.execute(
        "INSERT INTO card(Name, Roll_no, Class, Subject, Marks, Grade, Attendance, Remarks, Exam_date, Teacher) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
        (Name, Roll_no, Class, Subject, Marks, Grade, Attendance, Remarks, Exam_date, Teacher)
    )
    conn.commit()
    conn.close()
def view():
    conn=sqlite3.connect('report.db')
    cursor=conn.cursor()
    print('\nView All Students: ')
    cursor.execute("SELECT * FROM card")
    rows=cursor.fetchall()
    print("ID | Roll_no | Name | Class | Subject | Marks | Grade | Attendance | Remarks | Exam_date | Teacher")
    print("-"*90)
    for row in rows:
        print(row)
    conn.close()
def score():
    conn=sqlite3.connect('report.db')
    cursor=conn.cursor()
    cursor.execute("SELECT Name,Marks FROM card WHERE Marks >80 ORDER BY Marks DESC ")
    rows=cursor.fetchall()
    for row in rows:
        print(row)
    conn.close()
def average():
    conn=sqlite3.connect('report.db')
    cursor=conn.cursor()
    cursor.execute("SELECT AVG(Marks) FROM card")
    avg=cursor.fetchone()[0]
    print(f"\nAverage Marks: {avg:.2f}")
    conn.close()
def main():
    card()  
    print("\nStudent Report Card System")
    while True:
        print("1. Add Students")
        print("2. View all Students")
        print("3. View High Score")
        print("4. View Class Average")
        print("0. Exit")
        try:
            choice = int(input("choice: ").strip())
            if choice == 1:
                add()
            elif choice == 2:
                view()
            elif choice == 3:
                score()
            elif choice == 4:
                average()
            elif choice == 0:
                print("Exiting---")
                break
            else:
                print("Invalid Choice.")
        except ValueError:
            print("Invalid Input, allow only integers.")

if __name__ == "__main__":
    main()
