import sqlite3
conn=sqlite3.connect('practice.db')
cursor=conn.cursor()
cursor.execute('''CREATE TABLE IF NOT EXISTS practice(
               id INTEGER PRIMARY KEY AUTOINCREMENT,
               name TEXT,
               class TEXT,
               marks INTEGER
               )
''')
conn.commit()
conn.commit()

conn.close()
conn=sqlite3.connect('practice.db')
cursor=conn.cursor()
cursor.execute("INSERT INTO practice(name,class,marks)VALUES('Ali','A',85)")
conn.commit()
cursor.execute('SELECT * FROM practice')
print(cursor.fetchall())
cursor.execute("SELECT * FROM practice WHERE marks >80")
print(cursor.fetchall())
cursor.execute('SELECT * FROM practice WHERE class="A" AND marks >80')
print(cursor.fetchall())
