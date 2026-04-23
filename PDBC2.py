import mysql.connector

#connection
conn = mysql.connector.connect(
    host= "localhost",
    user="root",
    password="yashraj123"
)
print("Connected")

cursor = conn.cursor()

cursor.execute("create database if not exists student")

conn = mysql.connector.connect(
    host = "localhost",
    user = "root",
    password = "yashraj123",
    database = "student"
)
print("using database")

cursor = conn.cursor()

cursor.execute('''
create table if not exists info(
               stu_id int primary key,
               roll_no int ,
               college text
               )
               ''')
print("Table Created")
conn.commit()

stu_data = [(1,49,"VIT"),(2,50,"PICT"),(3,51,"COEP")]

cursor.executemany("insert ignore into info(stu_id,roll_no,college)values(%s,%s,%s)",stu_data)
conn.commit()
print("Inserted data")

cursor.execute("select * from info")
data = cursor.fetchall()
print(data)
conn.commit()

cursor.execute("update info set roll_no = %s where stu_id = %s",(22,2))
conn.commit()

cursor.execute("select * from info")
data = cursor.fetchall()
print(data)
conn.commit()