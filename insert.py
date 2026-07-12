import sqlite3
conn=sqlite3.connect('univ.db')
cursor=conn.cursor()
cursor.execute('insert into dept values(50,"chem")')
conn.commit()
cursor.close()
conn.close()