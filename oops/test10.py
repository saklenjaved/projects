class Student():
    def __init__(self, name, grade):
        self.name = name
        self.grade = grade 
        
    def __str__(self):
        return f"{self.name}'s grade is {self.grade}"
    
    
student1 = Student("Saklen", 80)
student2 = Student("Faruk", 85)
student3 = Student("Karan", 39)
student4 = Student("Ayan", 56)
student5 = Student("Sabbir", 70)


class ClassRoom():
    def __init__(self, name):
        self.name = name
        self.students_list = []
        
    def add_student(self, student):
        self.students_list.append(student)
        print(f"The {student.name} was enrolled in class {self.name}")
        
    def top_student(self):
        highest_grade = 0
        top_scorer = ""
        for student in self.students_list:
            if student.grade > highest_grade:
                highest_grade = student.grade
                top_scorer = student.name
        return f"Topper Student {top_scorer}'s marks is : {highest_grade}"
    
    def failed_students(self):
        fail_students = ""
        fails_grade = 0
        for student in self.students_list:
            if student.grade < 40:
                fails_grade += student.grade
                fail_students = student.name
        return f"Fail Student {fail_students}'s marks is {fails_grade}"
        
    def __str__(self):
        all_students = ""
        for student in self.students_list:
            all_students += student.name + ", "
        return f"Total {len(self.students_list)} students in {self.name} class.\nAll Students name is: {all_students}"
    
    
classroom1 = ClassRoom("10th")
classroom1.add_student(student1)
classroom1.add_student(student2)
classroom1.add_student(student3)
classroom1.add_student(student4)
classroom1.add_student(student5)
print("----")
print(classroom1.top_student())
print("----")
print(classroom1.failed_students())
print("----")
print(classroom1)









class Student():
    def __init__(self, name, age, roll_no):
        self.name = name
        self.age = age
        self.roll_no = roll_no
        
    def __str__(self):
        return f"Student: {self.name} | Age: {self.age} | Roll No: {self.roll_no} |."
    

saklen = Student("Saklen", 21, 1)
zishan = Student("Zishan", 20, 3)
karan = Student("Karan", 21, 7)

# print(student1)
# print(student2)
# print(student3)

class ClassRoom(Student):
    def __init__(self, standard):
        self.standard = standard
        self.student_list = []
        
    def add_student(self, student):
        self.student_list.append(student)
        return f"{student.name} is enrolled in class {self.standard}"
    
    
    def __str__(self):
        all_students = ""
        for student in self.student_list:
            all_students += str(student.name) + ", "
        
        return f"Class: {self.standard} all students: {all_students}\n "
    
student1 = ClassRoom("12th")
print(student1.add_student(saklen))
print(student1.add_student(karan))
print(student1.add_student(zishan))

print(student1)