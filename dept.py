
import sqlite3
conn=sqlite3.connect('univ.db')
cursor=conn.cursor()
cursor.execute('select * from dept')
rows=cursor.fetchall()
for row in rows:
    print(row)
cursor.close()
conn.close()