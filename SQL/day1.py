import sqlite3
conn=sqlite3.connect('students.db')
cursor=conn.cursor()
#create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS students(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    class TEXT,
    marks INTEGER)              
""")
cursor.execute("INSERT INTO students(name,class,marks)VALUES('ali','A',85)")
cursor.execute("INSERT INTO students(name,class,marks)VALUES('aliya','A',88)")
cursor.execute("INSERT INTO students(name,class,marks)VALUES('alian','A',89)")
conn.commit()
print("\nAll Students:")
cursor.execute("SELECT * FROM students")
for row in cursor.fetchall():
    print(row)