def add(a,b):
    c = a + b
    return c


def subtract (a,b):
    c = a - b
    return c


print("welcome to Irfan's calculator")
operation = input("Press 1 for Addition, 2 for Subtraction")
first_number = int(input("Enter first number"))
second_number = int(input("Enter second number"))


if operation == "1":
    print("you had selected addition")
    answer = add(first_number, second_number)
    print("your answer is", answer)
elif operation == "2":
    print("you had selected subtraction")
    answer = subtract(first_number, second_number)
    print("your answer is", answer)
else:
    print("only 1 or 2 is allowed. you selected something else")
    print("System shutdown")