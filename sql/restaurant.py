import pymysql

try:
    # 1. Establish the connection
    connection = pymysql.connect(
        host="localhost",
        user="test",
        password="test",
        database="restaurant"
    )
    
    # 2. Create a cursor object
    with connection.cursor() as cursor:
        # 3. Define and execute your SQL query
        sql = "SELECT * FROM menu_item"
        cursor.execute(sql)
        columns = []
        for each in cursor.description:
            columns.append(each[0])
        print("columns")
        print(columns)
        
        
        # 4. Fetch the results
        results = cursor.fetchall()
        data = []
        for row in results:
            customer = {}
            customer[columns[0]] = row[0]
            customer[columns[1]] = row[1]
            customer[columns[2]] = row[2]
            customer[columns[3]] = row[3]
            data.append(customer)
        print(data)
            
    # 5. Close the connection
    connection.close()
    
except pymysql.MySQLError as e:
    print(f"Error: {e}")