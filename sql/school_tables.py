import pymysql

connection = pymysql.connect(
    host="localhost",
    user="test",
    password="test",
    database="school2"
)

with connection.cursor() as cursor:
    sql1 = "create table if not exists students(student_id int auto_increment primary key, student_name varchar(20) unique, age int(10), gender varchar(10))"
    cursor.execute(sql1)

    sql2 = "create table if not exists subject(subject_id int auto_increment primary key, subject_name varchar(20) unique)"
    cursor.execute(sql2)
    
    sql3 = "create table if not exists teacher(teacher_id int auto_increment primary key, teacher_name varchar(20) unique, subject_id int(11), constraint fk_teacher_subject foreign key (subject_id) references subject(subject_id) on delete restrict on update cascade) "
    cursor.execute(sql3)
    
    sql4 = "create table if not exists marksheet(marksheet_id int auto_increment primary key, student_id int(11) unique, subject_id int(11), marks int(10), constraint fk_marksheet_student foreign key (student_id) references students(student_id) on delete restrict on update cascade, constraint fk_marksheet_subject foreign key (subject_id) references subject(subject_id) on delete restrict on update cascade)"
    cursor.execute(sql4)
    
    print("Table Created")
    
connection.close()




