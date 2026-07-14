# x - variable


x = 5
y = "John"

print(x)
print(y)


a = str(3)
b = int(3)
c = float(3)



# Assign Multiple values

x,  y, z = "Orange", "Banana", "Cherry"
print(x)
print(y)
print(z)



# Output Variables

a = "Python"
b = "is"
c = "Awesome"

print(a, b, c)
print(a + b + c)



# Global Variable

def myFunc():
    global x
    x = "fantastic"
    
myFunc()
print("Python is ", x)