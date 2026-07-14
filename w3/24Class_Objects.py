# Class and Object

class MyClass():    # Class
    x = 5
    
p1 = MyClass()   # Object
print(p1.x)

del p1


class Myclass():
    x = 5
    
p1 = MyClass()
p2 = MyClass()
p3 = MyClass()

print(p1.x)
print(p2.x)
print(p3.x)



# The __init__() Method

class Person():
    def __init__(self, name, age):
        self.name = name
        self.age = age
        