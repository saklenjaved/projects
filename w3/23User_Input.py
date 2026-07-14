# # User Input


# print("Enter Your Name :")
# name = input()
# print(f"Hell0 {name}")


# name = input("Enter your name :")
# print(f"Hello {name}")



# # Multiple Inputs

# name = input("Enter your name :")
# print(f"Hello {name}")
# fav1 = input("What is your favorite animal :")
# fav2 = input("What is your favorite color :")
# fav3 = input("What is your number :")

# print(f"Do you want a {fav2} {fav1} with {fav3} legs ?")




# Validate input()

y = True
while y == True:
    x = input("Enter a Number :")
    try:
        x = float(x);
        y = False
    except:
        print("Wrong input, please try again.")
        
print("Thank You!")
