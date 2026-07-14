# Python Arguments
# Python *args and **kwargs
# Python Scope


def my_function():
    print("Hello from a function")

my_function()
my_function()


def fahrenhiet_to_celsius(fahrenhit):
    return(fahrenhit - 32) * 5 / 9

print(fahrenhiet_to_celsius(77))
print(fahrenhiet_to_celsius(95))
print(fahrenhiet_to_celsius(50))



# Return values

def get_greeting():
    return "Hello from a Function"

message = get_greeting()
print(message)


# arguments
# A function with one argument:

def my_function(fname):
    print(fname + " Refsnes")
    
my_function("Enil")
my_function("Tobias")
my_function("Linus")


# Parameters vs Arguments

def my_function(name):  # name is parameter
    print("Hello", name)
    
my_function("Enil")   # "Enil" is argument



# Default Parameter Values

def my_function(name = "friend"):
    print("Hello", name)
    
my_function("Enil")
my_function("Tobias")
my_function()
my_function("Linus")


def my_function(animal, name):
    print("I have a", animal)
    print("My", animal + "'s name is", name)

my_function(animal = "dog", name = "Buddy") 



# Mixing Positional and Keyword Arguments

def my_function(animal, name, age):
    print("I have a", age, "years old", animal, "named", name)
    
my_function("dog", name="Buddy", age=5)



# Passing Different Data Types

def my_function(fruits):
    for fruit in fruits:
        print(fruit)
        
my_fruits = ["apple", "banana", "cherry"]
my_function(my_fruits)


# return values

def my_function(x, y):
    return x + y

result = my_function(5, 3)
print(result)


# Keyword-Only Arguments

def my_function(*, name):
    print("Hello", name)
    
my_function(name="Emil")


# Python *args and **kwargs

# Arbitrary Arguments - *args
# If you do not know how many arguments
# will be passed into your function, add a * before the parameter name.


def my_function(*kids):
    print("The youngest child is " + kids[2])

my_function("Emil", "Tobias", "Linus")


def my_function(*args):
  print("Type:", type(args))
  print("First argument:", args[0])
  print("Second argument:", args[1])
  print("All arguments:", args)

my_function("Emil", "Tobias", "Linus")



# Using *args with Regular Arguments

def my_function(greeting, *names):
    for name in names:
        print(greeting, name)
        
my_function("Hello", "Emil", "Tobias", "Linus")



def my_function(*numbers):
    total = 0
    for num in numbers:
        total += num
    return total

print(my_function(1, 2, 3))
print(my_function(10, 20, 30, 40))
print(my_function(5))



# Arbitrary Keyword Arguments - **kwargs
# If you do not know how many keyword arguments
# will be passed into your function, add two asterisks ** before the parameter name.

def my_function(**kid):
    print("His last name is " + kid['lname'])
    
my_function(fname = "Tobias", lname = "Refsnes")




# Combining *args and **kwargs

def my_function(title, *args, **kwargs):
    print("Title:", title)
    print("Positional arguments :", args)
    print("Keyword arguments :", kwargs)

my_function("User Info", "Emil", "Tobias", age = 25, city = "Osio")


# Python Scope


# Local Scope
# A variable created inside a function is available inside that function:

def myFunc():
    x = 300   # local scope
    print(x)

myFunc()


# Function Inside Function

def myFunc():
    x = 300
    def myinnerfunc():
        print(x)
    myinnerfunc()

myFunc()


# Global Scope

# A variable created outside of a function is global and can be used by anyone:


x = 300
def myFunc():
    print(x)
    
myFunc()
print(x)


