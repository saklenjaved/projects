import pymysql

connection = pymysql.connect(
    host="localhost",
    user="test",
    password="test",
    database="railway_station"
)

with connection.cursor() as cursor:
    sql = "update train set destination = %s where train_name = %s"
    
    new_destination = "Mumbai"
    train_to_update = "Vande Bharat"
    
    cursor.execute(sql, (new_destination, train_to_update))
    
    connection.commit()
    print("Updated Successfully")
    
connection.close()