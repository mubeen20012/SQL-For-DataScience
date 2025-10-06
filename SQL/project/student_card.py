#Project: Student Report Card System
import sqlite3
def project():

  conn=sqlite3.connect('students.db')
  cursor=conn.cursor()
  cursor.execute('''CREATE TABLE IF NOT EXISTS students(
      id INTEGER PRIMARY KEY AUTOINCREMENT,
      name TEXT,
      class TEXT,
      marks INTEGER)
    ''')
  conn.commit()
  conn.close()
  def add_students():
    name=input("Enter Name: ").strip().title()
    cls=input("Enter Class: ").strip().title()
    try:
      marks=int(input("Marks: ").strip())
    except ValueError:
      print("Invalid Input, allow onlyintegers.")
      return
    cursor.execute('INSERT INTO students(name,cls,marks) VALUES(?,?,?)',(name,cls,marks))
    conn.commit()
    print(f"Student {name} Added Successfully")
  while True:
    print("\nStudent Report Card System")
    print("Add Student")
    print("View All Student")
    print("View High Score")
    print("View Class Average")
    print("Exit")
    try:
      choice=int(input("Choice: ").strip())
      if choice==1:
        add_students()
    except ValueError:
      print("Invalid Input, allow only integers.")
project()

 