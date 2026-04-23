import sqlite3

conn = sqlite3.connect('cricket_player_new.db')
print("Connect")

cursor = conn.cursor()
cursor.execute(
    '''
    CREATE table if not exists players(
    jerNo integer primary key,
    playerName text,
    avg real);
'''
)

conn.commit()

cursor.execute("insert into players(jerNo,playerName,avg)values(?,?,?)",(18,'Virat',58.6))
print("Data added")
conn.commit()

player = [(7,'Dhoni',50.2),(45,'Rohit',48.5),(10,'Sachin',54.1 )]

cursor.executemany("Insert into players(jerNo,playerName,avg)values(?,?,?)",player)
print("Data added")
conn.commit()

cursor.execute("select * from players")
data = cursor.fetchall()
print(data)
conn.commit()