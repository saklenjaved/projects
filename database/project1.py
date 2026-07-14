import pymysql



def add_new_book():
    connection = pymysql.connect(
        host="localhost",
        user="test",
        password="test",
        database="library"
        )
    
    try:
        with connection.cursor() as cursor:
            sql = "insert ignore into book(title, author, total_copies) values (%s, %s, %s)"
            
            data = ("Harry Potter", "J. K. Rowlin", 40)
            
            cursor.execute(sql, (data))
            connection.commit()
            print("Book Insert Successfull")
            
        connection.close()
    except pymysql.MySQLError as e:
        print(f"Error: {e}")
    



def add_new_member():
    
    connection = pymysql.connect(
        host="localhost",
        user="test",
        password="test",
        database="library"
        )
    try:
        with connection.cursor() as cursor:
            sql = "insert into member(member_name, phone, email) values (%s, %s, %s)"
            
            data = ("Saklen", "8849632534", "saklenmanek@gmail.com")
            
            cursor.execute(sql, (data))
            connection.commit()
            print("Member Insert Successfull")
        connection.close()
    
    except pymysql.Error as e:
        print(f"Error: {e}")
    



def borrow_book():
    connection = pymysql.connect(
        host="localhost",
        user="test",
        password="test",
        database="library"
        )
    
    try:
        with connection.cursor() as cursor:
            sql = "insert ignore into borrowings(member_id, book_id, issue_date, return_date, status) values (%s, %s, %s, %s, %s)"
            
            data = (1, 1, "2026-07-01", "2026-07-07", "Returned")
            
            cursor.execute(sql, (data))
            connection.commit()
            print("Borrowing Data Insert Successfull")
        connection.close()
    
    except pymysql.Error as e:
        print(f"Error: {e}")
    



def all_books():
    connection = pymysql.connect(
        host="localhost",
        user="test",
        password="test",
        database="library"
    )
    
    try:
        with connection.cursor() as cursor:
            sql = "select * from book"
            
            cursor.execute(sql)
            columns = []
            for each in cursor.description:
                columns.append(each[0])
            
            result = cursor.fetchall()
            data = []
            for row in result:
                books = {}
                books[columns[0]] = row[0]
                books[columns[1]] = row[1]
                books[columns[2]] = row[2]
                books[columns[3]] = row[3]
                
                data.append(books)
            print(f"{columns[0]:<10} {columns[1]:<15} {columns[2]:<10} {columns[3]:>18}")
            print("-" * 60)
            print(f"{data[0]['book_id']:<10} {data[0]['title']:<15} {data[0]['author']:>10} {data[0]['total_copies']:>6}")
            
        connection.close()
    except pymysql.Error as e:
        print(f"Error: {e}")
        
