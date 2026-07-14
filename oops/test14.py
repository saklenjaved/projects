class Person():
    def __init__(self, name, age):
        self.name = name
        self.age = age
        
    def introduce(self):
        return f"I am {self.name}."
    
    
class Student(Person):
    def __init__(self, name, age, grade):
        super().__init__(name, age)
        self.grade = grade
    
    def introduce(self):
        return f"{super().introduce()}, Grade: {self.grade}"

student1 = Student("Saklen", 21, 80)
print(student1.introduce())

class Teacher(Person):
    def __init__(self, name, age, subject):
        super().__init__(name, age)
        self.subject = subject


    def introduce(self):
        return f"{super().introduce()}, Subject: {self.subject}"
    

teacher1 = Teacher("Karan", 22, "English")
print(teacher1.introduce())