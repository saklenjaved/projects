import pymysql

connection = pymysql.connect(
    host="localhost",
    user="test",
    password="test",
    database="school2"
)

with connection.cursor() as cursor:
    sql = "insert ignore into students(student_name, age, gender) values (%s, %s, %s)"
    
    data = [
        ('Saklen', 21, 'Male'),
        ('Zishan', 20, 'Male'), 
        ('Faruk', 10, 'Male'),
        ('Aahil', 7, 'Male'),
        ('Karan', 21, 'Male'),
        ('Sabir', 21, 'Male')
    ]
    
    cursor.executemany(sql, data)
    
    connection.commit()
    
    print("Insert Successful")
    
connection.close()
    