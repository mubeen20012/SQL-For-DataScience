import sqlite3
conn=sqlite3.connect('students.db')
cursor=conn.cursor()
cursor.execute('''
CREATE TABLE IF NOT EXISTS students(
               id INTEGER PRIMARY KEY AUTOINCREMENT,
               name TEXT,
               class TEXT,
               marks INTEGER)
''')
cursor.execute("INSERT INTO students(name,class,marks)VALUES('ali','A',85)")
conn.commit()
print('\nAll Students: ')
cursor.execute('SELECT * FROM students')
print(cursor.fetchall())
print('\nHigh Score: ')

cursor.execute('SELECT name,marks FROM students WHERE marks >85')
print(cursor.fetchall())
print('\nStudents Ordered By Marks: ')
cursor.execute('SELECT name, marks FROM students ORDER BY marks DESC')
print(cursor.fetchall())
conn.close()


