a = 5
b = 3

def sum(a, b):
    print(a + b)
    return a + b


def substract(a, b):
    print(a - b)
    return a - b
    

def multiply(a, b):
    print(a * b)
    return a * b


def divide(a, b):
    print(a / b)
    return a / b


dict = {}
dict['sum'] = sum(a, b)
dict['substract'] = substract(a, b)
dict['multiply'] = multiply(a, b)
dict['divide'] = divide(a, b)

print(dict)