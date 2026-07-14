# Python Decorators

# Basic decorator

def changecase(func):
    def myinner():
        return func().upper()
    return myinner

@changecase
def myfunction():
    return "Hello Sally"

print(myfunction())


def my_decorator(func):
    def wrapper():
        print("Before the function runs.")
        func()
    return wrapper

@my_decorator
def hello():
    print("Hello!")
    
hello()

@my_decorator
def myName():
    print("My name is Saklen.")
myName()



# *args and **kwargs

def changeCase(func):
    def inner(*args, **kwargs):
        return func(*args, **kwargs).upper()
    return inner

@changeCase
def myFunction(name):
    return "Hello" + name

print(myFunction("John"))



# Multiple Decorators

def changecase(func):
    def inner():
        return func().upper()
    return inner

def addgreeting(func):
    def inner():
        return "hello " + func() + " Have a good day!"
    return inner

@changecase
@addgreeting
def myfunction():
    return "Tobias"

print(myfunction())



# Preserving Function Metadata


def myfunction():
    return "Have a great day!"

print(myfunction.__name__)





