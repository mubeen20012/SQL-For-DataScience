# Project: School Database Management System
import sqlite3

def school():
    conn = sqlite3.connect('school.db')
    cursor = conn.cursor()

    # 1. create table of teachers
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS teachers(
            teacher_id INTEGER PRIMARY KEY AUTOINCREMENT,
            teacher_name TEXT NOT NULL,
            email TEXT UNIQUE,
            department TEXT
        )
    ''')
    # 2. create table of courses
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS courses(
            course_id INTEGER PRIMARY KEY AUTOINCREMENT,
            course_name TEXT NOT NULL,
            teacher_id INTEGER,
            semester TEXT,
            FOREIGN KEY(teacher_id) REFERENCES teachers(teacher_id)
        )
    ''')
    # 3. create table of students
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS students(
            student_id INTEGER PRIMARY KEY AUTOINCREMENT,
            roll_no INTEGER UNIQUE,
            name TEXT,
            gender TEXT CHECK(gender IN('M','F')),
            Class TEXT NOT NULL,
            marks INTEGER DEFAULT 0,
            course_id INTEGER,
            FOREIGN KEY(course_id) REFERENCES courses(course_id)
        )
    ''')
    conn.commit()
    conn.close()
def Add_Teacher():
    conn = sqlite3.connect('school.db')
    cursor = conn.cursor()
    teacher_name=input("Enter Teacher Name: ").strip().title()
    email=input("Enter Email: ").strip()
    department=input("Enter Department: ").strip()
    cursor.execute('INSERT INTO teachers(teacher_name,email,department)VALUES(?,?,?)',(
        teacher_name,email,department
    ))
    conn.commit()
    print(f"Teacher {teacher_name} has been added successfully in the school database.")
    conn.close()
def Add_Course():
    conn = sqlite3.connect('school.db')
    cursor = conn.cursor()
    course_name=input("Enter Course Name: ").strip().title()
    try:
        teacher_id=int(input("Enter Teacher ID: ").strip())
    except ValueError:
        print("Invalid Input, allow only integers.")
        return
    semester=input("Enter Semester: ").strip()
    cursor.execute('INSERT INTO courses(course_name,teacher_id,semester)VALUES(?,?,?)',(
        course_name,teacher_id,semester
    ))
    conn.commit()
    print(f"Course {course_name} has been added successfully in the school database.")
    conn.close()
def Add_Student():
    conn = sqlite3.connect('school.db')
    cursor = conn.cursor()
    name=input("Enter Student Name: ").strip().title()
    try:
        roll_no=int(input("Enter Roll_No: ").strip())
        course_id=int(input("Enter Course_Id: ").strip())
        marks=int(input("Enter Marks: ").strip())

    except ValueError:
        print("Invalid Input, allow only integers.")
        return
    gender=input("Enter Gender: ").strip().title()
    Class=input("Enter Class: ").strip()
    cursor.execute('INSERT INTO students(roll_no, name, gender, Class, marks, course_id) VALUES(?,?,?,?,?,?)',(
    roll_no, name, gender, Class, marks, course_id
))

    conn.commit()
    print(f"Student {name} has been added successfully in the school database.")
    conn.close()

def View_Teacher():
    conn = sqlite3.connect('school.db')
    cursor = conn.cursor()
    print(f"\nTeachers List: ")
    cursor.execute('SELECT * FROM teachers')
    teachers=cursor.fetchall()
    for teacher in teachers:
        print(teacher)
    conn.close()
def View_Student():
    conn = sqlite3.connect('school.db')
    cursor = conn.cursor()
    print(f"\nStudents List: ")
    cursor.execute('SELECT * FROM students')
    students=cursor.fetchall()
    for student in students:
        print(student)
    conn.close()
def View_Score():
    conn = sqlite3.connect('school.db')
    cursor = conn.cursor()
    print(f"\nScores List: ")
    cursor.execute('SELECT name,marks FROM students WHERE marks >80')
    students=cursor.fetchall()
    for student in students:
        print(student)
    conn.close()
def Class_Average():
    conn = sqlite3.connect('school.db')
    cursor = conn.cursor()
    print(f"\nClass Average List: ")
    cursor.execute('SELECT Class,AVG(marks) FROM students GROUP BY Class')
    for row in cursor.fetchall():  
        print(f"Class {row[0]} -> Average Marks {row[1]:.2f}")
    conn.close()
def main():
    school()
    while True:
       print('\n--- School Database ---')
       print('1. Add Teacher')
       print('2. Add Course')
       print('3. Add Student')
       print('4. View Teacher')
       print('5. View All Students')
       print('6. View High Scorers (>80)')
       print('7. Class Averages')
       print('8. Total Students Per Class')
       print('9. Topper Per Class')
       print('10. View Students with Courses (JOIN)')
       print('11. View Courses with No Students (RIGHT JOIN simulated)')
       print('0. Exit')
       try:
           choice=int(input("Choice: ").strip())
           if choice==1:
               Add_Teacher()
           elif choice==2:
               Add_Course()
           elif choice==3:
               Add_Student()
           elif choice==4:
               View_Teacher()
           elif choice==5:
               View_Student()
           elif choice==6:
               View_Score()
           elif choice==7:
               Class_Average()
           elif choice==0:
               print("Exiting----")
               break
           else:
               print("Invalid input.")
       except ValueError:
           print("Invalid Input, allow only integers.")
if __name__=='__main__':
    main()
               


