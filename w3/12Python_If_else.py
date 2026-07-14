a = 33
b = 200

if b > a:
    print("b is greater than a")
    
    

# Multiple Statements in If Block

age = 20
if age >= 18:
    print("You are an adult.")
    print("You can Vote.")
    print("You have full legal rights.")
    
    
    
# Using Variables in Conditions

is_logged_in = True
if is_logged_in:
    print("Welcome Back!")
    
    
    
# The Elif Keyword

a = 33
b = 33
if a > b:
    print("b is greater than a")
elif a == b:
    print("a and b are equal")
    

# Multiple Elif Statements

score = 75

if score >= 90:
    print("Grade: A")
elif score >= 80:
    print("Grade: B")
elif score >= 70:
    print("Grade: C")
elif score >= 60:
    print("Grade: D")
    
age = 25

if age < 13:
    print("You are a Child.")
elif age < 20:
    print("You are a Teenager")
elif age < 65:
    print("You are an adult")
elif age >= 65:
    print("You are a Senior")
    
# Else Keyword

a = 200
b = 33

if b > a:
    print("b is greater than a")
elif a == b:
    print("a and b are equal")
else:
    print("a is greater than b")

# Else without Elif

a = 200
b = 33

if b > a:
    print("b is greater than a")
else:
    print("b is not greater than a")
    
    
# If-Elif-Else Chain

temperature = 22

if temperature > 30:
    print("It's hot outside!")
elif temperature > 20:
    print("It's Warm outside")
elif temperature > 10:
    print("It's Cool outside")
else:
    print("It's cold outside!")
    

# Shorthand if

a = 5
b = 2
if a > b: print("a is greater than b")

# If..else
a = 5
b = 2
print("A") if a > b else print("B")


# Multiple Conditions on One Line
a = 330
b = 330
print("A") if a > b else print("=") if a == b else print("B")


username = ""
display_name = username if username else "Guest"
print("Welcome,", display_name)


# Python Logical Operators

# AND operator

a = 200
b = 33
c = 500
if a > b and c > a:
    print("Both conditions are True.")
    
# OR operator

a = 200
b = 33
c = 500
if a > b or a > c:
    print("At least one of the conditions is true.")

# NOT operator

a = 200
b = 33
c = 500
if not a > b:
    print("a is NOT greater than b")
    

# Combining Multiple Operators

age = 25
is_student = False
has_discount_code = True

if (age < 18 or age > 65) and not is_student or has_discount_code:
    print("Discount applies!")
    

username = "Tobias"
password = "secret123"
is_verified = True

if username and password and is_verified:
    print("Login Successful")
else:
    print("Login Failed")
    
    
# Nested if

x = 41
if x > 10:
    print("Above ten,")
    if x > 20:
        print("and also above 20!")
    else:
        print("but not above 20!")
        
        
age = 25
has_licence = True

if age >= 18:
    if has_licence:
        print("You can Drive.")
    else:
        print("You need a Licence.")
else:
    print("You are to young to drive.")
    
    
# Multiple levels of Nesting

score = 85
attendance = 90
submitted = True

if score >= 60:
    if attendance >= 80:
        if submitted:
            print("Pass with good standing!")
        else:
            print("pass but missing assignment!")
    else:
        print("pass but low attendance!")
else:
    print("Fail")
    
    
# Pass statement

age = 16

if age < 18:
    pass 
    # print("excellent")
else:
    print("Access Granted")
    
    

    