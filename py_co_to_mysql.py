import mysql.connector

conn=mysql.connector.connect(host='localhost',username='root',password='Root@Pass123',database='reg')

print(conn)
