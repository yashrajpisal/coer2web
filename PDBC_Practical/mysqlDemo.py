import mysql.connector

conn = mysql.connector.connect(
    host = "localhost",
    user = "root",
    password = "yashraj123",
)
print("Connected")
cursor = conn.cursor()
cursor.execute("create database if not exists PlayerInfo")

conn = mysql.connector.connect(
    host =  "localhost",
    user =  "root",
    password = "yashraj123",
    database = "PlayerInfo"
)
print("Using database")

cursor = conn.cursor()

cursor.execute('''
create table if not exists player_info(
               jerNo integer primary key,
               playerName text,
               avg real)
               ''')
print("Table Created")
conn.commit()

player = [(7,"Dhoni",50.2),(45,"Rohit",48.5),(10,"Sachin",54.1 )]

cursor.executemany("insert into player_info(jerNo,playerName,avg)values(%s,%s,%s)",player)
print("Data added")

conn.commit()