import pymysql

connection = pymysql.connect(
    host="localhost", 
    user="test",
    password="test",
    database="railway_station"
)

with connection.cursor() as cursor:
    sql = "insert into train(train_name, source, destination) values (%s, %s, %s)"
    
    cursor.execute(sql, ('Vande Bharat', 'Ahemadabad', 'Jamnagar'))
    connection.commit()    
    print("Record Insert Successfully.")
    
connection.close()
    