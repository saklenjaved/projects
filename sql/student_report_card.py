import pymysql

connection = pymysql.connect(
    host="localhost",
    user="test",
    password="test",
    database="school_db"
)

with connection.cursor() as cursor:
    student_name = input("Enter Student Name: ")
    sql = """
    select student.student_name, report_card.marks, subject.subject_name
    from report_card
    join student on report_card.student_id = student.student_id
    join subject on report_card.subject_id = subject.subject_id
    where student.student_name = %s
    """
    
    cursor.execute(sql, (student_name))
    
    columns = []
    for each in cursor.description:
        columns.append(each[0])
    # print(columns)
    
    result = cursor.fetchall()
    data = []
    for row in result:
        students = {}
        students[columns[0]] = row[0]
        students[columns[1]] = row[1]
        students[columns[2]] = row[2]
        data.append(students)
    print(data)

connection.close() 