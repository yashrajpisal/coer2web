

import sqlite3

#Connection
conn = sqlite3.connect("database_file.db")
print("connected")

#bridge
cursor = conn.cursor()

cursor.execute('''
create table if not exists student(
               std_id int primary key,
               roll_no int ,
               college text)
               ''')

conn.commit()
#insert data
cursor.execute("insert into student(std_id,roll_no,college)values(?,?,?)",(1,49,"VIT"))

#print("Inserted")
#conn.commit()

#show
cursor.execute("select * from student")
data = cursor.fetchall()
print(data)
conn.close()