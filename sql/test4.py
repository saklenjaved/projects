import pymysql

connection = pymysql.connect(
    host="localhost",
    user="test",
    password="test"
    )

with connection.cursor() as cursor:
    sql = "CREATE DATABASE IF NOT EXISTS school2"
    
    cursor.execute(sql)
    
    print("Database Created")
    
connection.close()