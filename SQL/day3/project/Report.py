import sqlite3

def project():
    conn = sqlite3.connect('report.db')
    cursor = conn.cursor()
    cursor.execute('''CREATE TABLE IF NOT EXISTS report(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        roll_no INTEGER,
        class TEXT,
        math_marks INTEGER,
        science_marks INTEGER,
        english_marks INTEGER,
        grade TEXT,
        teacher TEXT,
        attendance REAL,
        remarks TEXT
        course_id INTEGER,
        FOREIGN KEY(course_id) REFERENCE courses(course_id))
    ''')
    conn.commit()
    conn.close()
    conn=sqlite3.connect('report.db')
    cursor=conn.cursor()
    cursor.execute('''CREATE TABLE IF NOT EXISTS courses(
        course_id INTEGER PRIMARY KEY AUTOINCREMENT,
        course_name TEXT NOT NULL)''')

def add():
    conn = sqlite3.connect('report.db')
    cursor = conn.cursor()
    name = input("Name: ").strip().title()
    try:
        roll_no = int(input("Roll_No: ").strip())
        math = int(input("Math Marks: ").strip())
        science = int(input("Science Marks: ").strip())
        english = int(input("English Marks: ").strip())
    except ValueError:
        print("Invalid input, allow only integers.")
        return

    Class = input("Class: ").strip().title()
    grade = input("Grade: ").strip().title()
    teacher = input("Teacher: ").strip().title()
    attendance = input("Attendance: ").strip().title()
    remarks = input("Remarks: ").strip().title()

    cursor.execute('''INSERT INTO report
        (name, roll_no, class, math_marks, science_marks, english_marks, grade, teacher, attendance, remarks)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)''',
        (name, roll_no, Class, math, science, english, grade, teacher, attendance, remarks))
    
    conn.commit()
    print(f"Student {name} added.")
    conn.close()

def view():
    conn = sqlite3.connect('report.db')
    cursor = conn.cursor()
    print("\nStudent List: ")
    cursor.execute('SELECT * FROM report')
    rows = cursor.fetchall()
    for row in rows:
        print(row)
    conn.close()

def score():
    conn = sqlite3.connect('report.db')
    cursor = conn.cursor()
    print('\nHigh Scorers (any subject >80): ')
    cursor.execute('''SELECT name, class, math_marks, science_marks, english_marks 
                      FROM report 
                      WHERE math_marks > 80 OR science_marks > 80 OR english_marks > 80''')
    marks = cursor.fetchall()
    for mark in marks:
        print(mark)
    conn.close()

def average():
    conn = sqlite3.connect('report.db')
    cursor = conn.cursor()
    print('\nAverage Marks (All Subjects Combined): ')
    cursor.execute('''SELECT class, AVG(math_marks + science_marks + english_marks)/3 
                      FROM report GROUP BY class''')
    for row in cursor.fetchall():
        print(f"Class {row[0]} -> Avg Marks: {row[1]:.2f}")
    conn.close()

def Total():
    conn = sqlite3.connect('report.db')
    cursor = conn.cursor()
    print('\nTotal Students Per Class: ')
    cursor.execute('SELECT class, COUNT(*) FROM report GROUP BY class')
    for row in cursor.fetchall():
        print(f"Class {row[0]} -> {row[1]} students")
    conn.close()

def Average_Marks():
    conn = sqlite3.connect('report.db')
    cursor = conn.cursor()
    print('\nSubject-wise Average Marks Per Class: ')
    cursor.execute('''SELECT class, AVG(math_marks), AVG(science_marks), AVG(english_marks) 
                      FROM report GROUP BY class''')
    for row in cursor.fetchall():
        print(f"Class {row[0]} -> Math: {row[1]:.2f}, Science: {row[2]:.2f}, English: {row[3]:.2f}")
    conn.close()

def topper():
    conn = sqlite3.connect('report.db')
    cursor = conn.cursor()
    print('\nTopper Per Class (Based on Total Marks): ')
    cursor.execute('''SELECT class, name, MAX(math_marks+science_marks+english_marks) 
                      FROM report GROUP BY class''')
    for row in cursor.fetchall():
        print(f"Class {row[0]} -> Topper {row[1]} with {row[2]} total marks")
    conn.close()

def main():
    project()
    print("\nStudent Report Card System")
    while True:
        print("1. Add Student")
        print("2. View all Students")
        print("3. View High Scores (>80 in any subject)")
        print("4. View Class Average")
        print("5. Total Students Per Class")
        print("6. Average Marks Per Class (Subject-wise)")
        print("7. Topper of Each Class")
        print("0. Exit")
        try:
            choice = int(input('Choice: ').strip())
            if choice == 1:
                add()
            elif choice == 2:
                view()
            elif choice == 3:
                score()
            elif choice == 4:
                average()
            elif choice == 5:
                Total()
            elif choice == 6:
                Average_Marks()
            elif choice == 7:
                topper()
            elif choice == 0:
                print("Exiting----")
                break
            else:
                print("Invalid choice.")
        except ValueError:
            print("Invalid input, allow only integers.")

if __name__ == '__main__':
    main()
