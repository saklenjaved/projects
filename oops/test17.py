class Person():
    def __init__(self, name, age):
        self.name = name
        self.age = age
        
    def introduce(self):
        return f"I am {self.name}, {self.age} years old."

p1 = Person("Saklen", 21)
p2 = Person("Faruk", 10)


class Student(Person):
    def __init__(self, name, age, grade, marks):
        super().__init__(name, age)
        self.grade = grade
        self.marks = marks
    
    def introduce(self):
        return f"{super().introduce()} | Grade: {self.grade} | Marks: {self.marks}"
    
student1 = Student("Saklen", 21, "A", 89)
student2 = Student("Sabbir", 21, "B", 70)
student3 = Student("Ayan", 20, "C", 50)

# print(student1.introduce())


class Teacher(Person):
    def __init__(self, name, age, subject, salary):
        super().__init__(name, age)
        self.subject = subject
        self.salary = salary
    
    def introduce(self):
        return f"{super().introduce()} | Subject: {self.subject} | Salary: {self.salary}"
    

teacher1 = Teacher("Karan", 22, "English", 22000)
teacher2 = Teacher("Adit", 32, "Hindi", 22000)

# print(teacher1.introduce())


class Principal(Person):
    def __init__(self, name, age, school_name):
        super().__init__(name, age)
        self.school_name = school_name
        
    def introduce(self):
        return f"{super().introduce()} | School: {self.school_name}"
    

p1 = Principal("Karan", 23, "ABC School")
# print(p1.introduce())


class School():
    def __init__(self, name):
        self.name = name
        self.staff_list = []
        self.students_list = []
        
    def add_staff(self, teacher):
        self.staff_list.append(teacher)
        return f"The Teacher named: {teacher.name} added in {self.name} School."
    
    def add_student(self, student):
        self.students_list.append(student)
        return f"The Student: {student.name} added in {self.name}"
    
    def total_strength(self):
        total_students = 0
        for student in self.students_list:
            total_students += 1
        
        total_staff = 0
        for teacher in self.staff_list:
            total_staff += 1
                                    
        return f"Total Students: {total_students} | Total Teachers: {total_staff}"

    
    def __str__(self):
        result = "School: " + self.name + "\n"
        result += "Total Strength: " + str(self.total_strength()) + "\n"
        result += "\nStaff:\n"
        for person in self.staff_list:
            result += person.introduce() + "\n"
        result += "\nStudents:\n"
        for student in self.students_list:
            result += student.introduce() + "\n"
            
        # result = f"School: {self.school_name}\n"
        # result += f"Total Strength: {self.total_strength()}\n"
        # result += "\nStaff\n"
        # for person in self.staff:
        #     result += person.introduce()
        # result += "\nStudents\n"
        
        # for student in self.student:
        #     result += student.introduce()
                        
        return result
    
s1 = School("ABC")

print(s1.add_student(student1))
print(s1.add_student(student2))
print(s1.add_student(student3))

print(s1.add_staff(teacher1))
print(s1.add_staff(teacher2))
print(s1.total_strength())

print(s1)
