import sqlite3
conn=sqlite3.connect('practice.db')
cursor=conn.cursor()
cursor.execute('''CREATE TABLE IF NOT EXISTS practice(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    class TEXT,
    marks INTEGER)
''')
cursor.execute("INSERT INTO practice(name,class,marks) VALUES('ali','A',98)")
cursor.execute("INSERT INTO practice(name,class,marks) VALUES('aliya','B',78)")
cursor.execute("INSERT INTO practice(name,class,marks) VALUES('aliyan','C',88)")
conn.commit()
cursor.execute('SELECT * FROM practice')
print(cursor.fetchall())
cursor.execute('SELECT name,class FROM practice')
print(cursor.fetchall())
cursor.execute('SELECT name,marks FROM practice WHERE marks >80')
print(cursor.fetchall())
#Find all students who scored more than 80.
cursor.execute('SELECT name,marks FROM practice WHERE marks >80')
print(cursor.fetchall())
#List students from Class “10th” only.
cursor.execute("SELECT * FROM practice WHERE class='A'")
print(cursor.fetchall())
#Show students whose marks are between 50 and 70.
cursor.execute("SELECT * FROM practice WHERE marks BETWEEN 50 AND 70")
print(cursor.fetchall())
#Show students who are NOT in Class “9th”.
cursor.execute("SELECT * FROM practice WHERE not class != 'c'")
print(cursor.fetchall())

conn.close()