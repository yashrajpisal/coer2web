import sqlite3
import mysql.connector

#1. connecr to sqlite and fetch data
sqlite_conn = sqlite3.connect("cricket_player_new.db")
sqlite_cursor = sqlite_conn.cursor()
sqlite_cursor.execute("select * from players")
all_players = sqlite_cursor.fetchall()
sqlite_conn.close()

#2. Connect to mysql to transfer the data 

mysql_conn = mysql.connector.connect(
    host = "localhost",
    user = "root",
    password = "yashraj123",
    database = "PlayerInfo"
)
mysql_cursor = mysql_conn.cursor()

#3 Insert the fetchedd data into MYSQL
#We use "INSERT IGNORE" so it doesn't   crash if the  ID already exists

mysql_query = "INSERT IGNORE INTO player_info(jerNo,playerName,avg) VALUES(%s,%s,%s)"
mysql_cursor.executemany(mysql_query,all_players)
mysql_conn.commit()

print(f"step 3 Complete: Migrated {mysql_cursor.rowcount} players from SQLite to MySQL!")
mysql_conn.close()